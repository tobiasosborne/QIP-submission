#!/usr/bin/env python3
"""
Back-fill arxiv_id for QIP talk records (qip_2025.json, qip_2026.json) by
querying the arXiv API.

Method (per task spec):
  - For each talk lacking an arxiv_id, strip TeX markup / special chars from
    the title, then query:
        http://export.arxiv.org/api/query?search_query=ti:"<title>"&max_results=5
  - If the exact-phrase query returns nothing, retry with:
        all:<6-8 most distinctive title words>
  - Accept a match ONLY if:
        (a) normalized-title similarity >= 0.90 (difflib ratio, and also
            checked via token-set ratio), AND
        (b) the arXiv submission date is plausible for that QIP edition
            (between Jan 1 two years before the conference, and the end of
            February of the conference year).
  - Record matched arxiv_id (versionless), match_score, matched_title.
  - Never guess: on any doubt, leave arxiv_id as null.
  - One HTTP request per 3 seconds, single requests.Session.
  - Writes a .bak of each JSON before editing, edits in place, and writes a
    markdown match report.
"""

import difflib
import json
import re
import shutil
import string
import sys
import time
import urllib.parse
from collections import Counter
from datetime import datetime, date
from pathlib import Path

import requests

DATA_DIR = Path("/home/tobias/Projects/QIP-submission/campaign/data/qip_talks")
REPORT_PATH = DATA_DIR / "backfill_report.md"

FILES = {
    2025: DATA_DIR / "qip_2025.json",
    2026: DATA_DIR / "qip_2026.json",
}

# Conference month for the plausible-date window (QIP is held Jan/Feb).
CONFERENCE_CUTOFF_MONTH = {
    2025: (2025, 2, 28),   # end of Feb 2025
    2026: (2026, 2, 28),   # end of Feb 2026
}

API_URL = "http://export.arxiv.org/api/query"
REQUEST_DELAY_SECONDS = 3.0
SIMILARITY_THRESHOLD = 0.90

ATOM_NS = "{http://www.w3.org/2005/Atom}"

STOPWORDS = {
    "the", "a", "an", "of", "and", "or", "for", "in", "on", "with", "to",
    "is", "are", "via", "from", "by", "as", "at", "into", "using", "under",
    "toward", "towards", "beyond", "between", "over", "its", "their", "it",
    "we", "not", "new", "than", "that", "this", "be", "can", "which",
}


def strip_tex(title: str) -> str:
    """Strip TeX markup and special characters from a title, leaving plain text."""
    t = title
    # Common TeX escapes for accented characters, e.g. \'{e}, \"{o}, \c{c}
    t = re.sub(r"\\[\'\"`^~ck.=uvHtbd]\{?(\w)\}?", r"\1", t)
    # Remove remaining backslash commands like \emph{...} -> keep inner text
    t = re.sub(r"\\[a-zA-Z]+\*?\{([^{}]*)\}", r"\1", t)
    # Drop math mode delimiters but keep contents
    t = t.replace("$", "")
    # Remove braces
    t = t.replace("{", "").replace("}", "")
    # Remove stray backslashes
    t = t.replace("\\", "")
    # Normalize whitespace
    t = re.sub(r"\s+", " ", t).strip()
    return t


def normalize_title(title: str) -> str:
    """Lowercase, strip punctuation, collapse whitespace, for similarity comparison."""
    t = strip_tex(title).lower()
    t = t.translate(str.maketrans("", "", string.punctuation))
    t = re.sub(r"\s+", " ", t).strip()
    return t


def title_similarity(a: str, b: str) -> float:
    """Return the max of difflib ratio and a token-set ratio between two normalized titles."""
    na, nb = normalize_title(a), normalize_title(b)
    ratio = difflib.SequenceMatcher(None, na, nb).ratio()

    tokens_a = set(na.split())
    tokens_b = set(nb.split())
    if tokens_a or tokens_b:
        common = tokens_a & tokens_b
        # token-set style score: overlap relative to the smaller/larger sets,
        # using a Jaccard-like measure but weighted more forgiving (sorted
        # intersection vs union of the "core" tokens), similar in spirit to
        # fuzzywuzzy's token_set_ratio.
        union = tokens_a | tokens_b
        token_set_score = len(common) / len(union) if union else 0.0
        # Also compute a difflib ratio on the sorted-token strings (handles
        # word reordering).
        sorted_a = " ".join(sorted(tokens_a))
        sorted_b = " ".join(sorted(tokens_b))
        sorted_ratio = difflib.SequenceMatcher(None, sorted_a, sorted_b).ratio()
        token_score = max(token_set_score, sorted_ratio)
    else:
        token_score = 0.0

    return max(ratio, token_score)


def distinctive_words(title: str, n=8):
    """Pick the n most distinctive (longest, non-stopword) words from a title."""
    t = strip_tex(title)
    words = re.findall(r"[A-Za-z0-9']+", t)
    candidates = [w for w in words if w.lower() not in STOPWORDS and len(w) > 1]
    if not candidates:
        candidates = words
    # Keep original order but prefer longer/more distinctive words if we must
    # truncate; sort a copy by length desc to pick which to keep, then
    # restore original order for the query text.
    if len(candidates) > n:
        keep_set = set(
            w for w in sorted(candidates, key=len, reverse=True)[:n]
        )
        # preserve original order, cap at n occurrences
        result = []
        for w in candidates:
            if w in keep_set and result.count(w) < candidates.count(w):
                result.append(w)
            if len(result) >= n:
                break
        return result[:n]
    return candidates


class ArxivClient:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update(
            {"User-Agent": "qip-backfill-script/1.0 (mailto:tobias.j.osborne@gmail.com)"}
        )
        self._last_request_time = 0.0

    def _throttle(self):
        elapsed = time.time() - self._last_request_time
        if elapsed < REQUEST_DELAY_SECONDS:
            time.sleep(REQUEST_DELAY_SECONDS - elapsed)

    def query(self, search_query: str, max_results=5, retries=6):
        params = {
            "search_query": search_query,
            "max_results": str(max_results),
        }
        last_err = None
        for attempt in range(retries):
            self._throttle()
            try:
                resp = self.session.get(
                    API_URL, params=params, timeout=30, allow_redirects=True
                )
                self._last_request_time = time.time()
                if resp.status_code == 429:
                    # Rate-limited: back off substantially longer than a
                    # normal transient error, per arXiv API etiquette, but
                    # capped so a single title can't consume unbounded time.
                    wait = min(20 * (attempt + 1), 90)
                    print(
                        f"    [warn] 429 rate-limited; backing off {wait}s "
                        f"(attempt {attempt + 1}/{retries})...",
                        file=sys.stderr,
                    )
                    time.sleep(wait)
                    self._last_request_time = time.time()
                    continue
                resp.raise_for_status()
                return resp.text
            except Exception as e:  # noqa: BLE001
                last_err = e
                self._last_request_time = time.time()
                wait = 5 * (attempt + 1)
                print(f"    [warn] request failed ({e}); retrying in {wait}s...", file=sys.stderr)
                time.sleep(wait)
        raise RuntimeError(f"arXiv API request failed after {retries} attempts: {last_err}")

    def probe(self, retries=5) -> bool:
        """Lightweight up-front check that the arXiv API is reachable and not
        rate-limiting us before committing to the full (potentially ~300
        query) run. Returns True if a normal 200 response with parseable XML
        came back."""
        try:
            xml = self.query("ti:%22quantum%22", max_results=1, retries=retries)
        except Exception as e:  # noqa: BLE001
            print(f"[probe] failed: {e}", file=sys.stderr)
            return False
        entries = parse_entries(xml)
        ok = len(entries) >= 0 and "<feed" in xml
        print(f"[probe] {'OK' if ok else 'unexpected response'}", file=sys.stderr)
        return ok

    def search_exact_phrase(self, title: str, max_results=5):
        clean = strip_tex(title)
        # Remove characters arXiv's search may choke on inside a quoted phrase.
        clean_for_query = re.sub(r'[":]', " ", clean)
        clean_for_query = re.sub(r"\s+", " ", clean_for_query).strip()
        q = f'ti:"{clean_for_query}"'
        xml = self.query(q, max_results=max_results)
        return parse_entries(xml)

    def search_distinctive_words(self, title: str, max_results=5):
        words = distinctive_words(title, n=8)
        if len(words) < 6:
            words = distinctive_words(title, n=len(words))
        q = "all:" + " AND ".join(words) if words else None
        if not q:
            return []
        xml = self.query(q, max_results=max_results)
        return parse_entries(xml)


def parse_entries(xml_text: str):
    """Parse arXiv Atom feed XML into a list of dicts: id, title, published, updated."""
    import xml.etree.ElementTree as ET

    entries = []
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return entries

    for entry in root.findall(f"{ATOM_NS}entry"):
        id_el = entry.find(f"{ATOM_NS}id")
        title_el = entry.find(f"{ATOM_NS}title")
        published_el = entry.find(f"{ATOM_NS}published")
        updated_el = entry.find(f"{ATOM_NS}updated")
        if id_el is None or title_el is None:
            continue
        raw_id = id_el.text.strip()
        # raw_id like http://arxiv.org/abs/2504.05547v2
        m = re.search(r"abs/([^v]+)v?(\d*)$", raw_id)
        arxiv_id = m.group(1) if m else raw_id.rsplit("/", 1)[-1]
        entries.append(
            {
                "arxiv_id": arxiv_id,
                "title": re.sub(r"\s+", " ", title_el.text or "").strip(),
                "published": published_el.text.strip() if published_el is not None else None,
                "updated": updated_el.text.strip() if updated_el is not None else None,
            }
        )
    return entries


def date_plausible(published_iso: str, conf_year: int) -> bool:
    """Check that the arXiv *first submission* date is plausible for the given QIP year.

    Window: Jan 1 two years before the conference year, through the end of
    February of the conference year (QIP is held in Jan/Feb; talks are
    typically submitted to QIP based on papers posted up to ~Nov/Dec of the
    prior year, but we allow a generous window per the task spec).
    """
    if not published_iso:
        return False
    try:
        pub_date = datetime.strptime(published_iso[:10], "%Y-%m-%d").date()
    except ValueError:
        return False
    lower = date(conf_year - 2, 1, 1)
    upper_y, upper_m, upper_d = CONFERENCE_CUTOFF_MONTH[conf_year]
    upper = date(upper_y, upper_m, upper_d)
    return lower <= pub_date <= upper


def best_match(entries, title: str, conf_year: int):
    """Return (entry, score) for the best plausible match, or (None, best_score_seen)."""
    best = None
    best_score = 0.0
    for e in entries:
        score = title_similarity(title, e["title"])
        if score > best_score:
            best_score = score
        if score >= SIMILARITY_THRESHOLD and date_plausible(e["published"], conf_year):
            if best is None or score > best[1]:
                best = (e, score)
    if best:
        return best[0], best[1]
    return None, best_score


MAX_CONSECUTIVE_QUERY_ERRORS = 4


class CircuitBreakerTripped(Exception):
    pass


def process_file(client: ArxivClient, year: int, path: Path, log_rows: list):
    data = json.loads(path.read_text())
    talks = data["talks"]

    n_total = len(talks)
    n_already = sum(1 for t in talks if t.get("arxiv_id"))
    n_matched = 0
    n_checked = 0
    n_no_candidates = 0
    n_below_threshold = 0
    n_date_rejected = 0

    print(f"\n=== QIP {year}: {n_total} talks, {n_already} already have arxiv_id ===")

    # Write the .bak backup once, up front, before any in-place edits.
    backup_path = path.with_suffix(path.suffix + ".bak")
    if not backup_path.exists():
        shutil.copy2(path, backup_path)

    def checkpoint():
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")

    consecutive_query_errors = 0

    for i, talk in enumerate(talks):
        if talk.get("arxiv_id"):
            continue
        title = talk.get("title", "")
        if not title.strip():
            continue
        n_checked += 1
        print(f"[{year}] ({i+1}/{n_total}) querying: {title[:80]!r}")

        try:
            entries = client.search_exact_phrase(title)
            query_mode = "exact_phrase"
            if not entries:
                entries = client.search_distinctive_words(title)
                query_mode = "distinctive_words"
        except Exception as e:  # noqa: BLE001
            print(f"    [error] giving up on this title after retries: {e}", file=sys.stderr)
            log_rows.append(
                {
                    "year": year,
                    "title": title,
                    "authors": talk.get("authors", ""),
                    "status": "query_error",
                    "query_mode": "n/a",
                    "matched_title": None,
                    "arxiv_id": None,
                    "match_score": None,
                }
            )
            consecutive_query_errors += 1
            if consecutive_query_errors >= MAX_CONSECUTIVE_QUERY_ERRORS:
                checkpoint()
                raise CircuitBreakerTripped(
                    f"{consecutive_query_errors} consecutive query failures in "
                    f"QIP {year} (likely a sustained upstream rate-limit/outage); "
                    "aborting the remaining run to avoid an unbounded retry loop. "
                    "Progress so far has been checkpointed; re-run the script "
                    "later to resume (already-filled arxiv_id talks are skipped)."
                )
            continue
        else:
            consecutive_query_errors = 0

        if not entries:
            n_no_candidates += 1
            log_rows.append(
                {
                    "year": year,
                    "title": title,
                    "authors": talk.get("authors", ""),
                    "status": "no_candidates",
                    "query_mode": query_mode,
                    "matched_title": None,
                    "arxiv_id": None,
                    "match_score": None,
                }
            )
            continue

        match, score = best_match(entries, title, year)
        if match is None:
            # Determine whether the best score seen was below threshold or
            # a date rejection, for reporting purposes.
            any_above_threshold = any(
                title_similarity(title, e["title"]) >= SIMILARITY_THRESHOLD
                for e in entries
            )
            if any_above_threshold:
                n_date_rejected += 1
                status = "date_rejected"
            else:
                n_below_threshold += 1
                status = "below_threshold"
            log_rows.append(
                {
                    "year": year,
                    "title": title,
                    "authors": talk.get("authors", ""),
                    "status": status,
                    "query_mode": query_mode,
                    "matched_title": entries[0]["title"] if entries else None,
                    "arxiv_id": None,
                    "match_score": round(score, 4),
                }
            )
            continue

        # Accept the match.
        talk["arxiv_id"] = match["arxiv_id"]
        talk["match_score"] = round(score, 4)
        talk["matched_title"] = match["title"]
        n_matched += 1
        print(f"    -> MATCH {match['arxiv_id']} (score={score:.3f}) : {match['title'][:80]!r}")
        checkpoint()
        log_rows.append(
            {
                "year": year,
                "title": title,
                "authors": talk.get("authors", ""),
                "status": "matched",
                "query_mode": query_mode,
                "matched_title": match["title"],
                "arxiv_id": match["arxiv_id"],
                "match_score": round(score, 4),
            }
        )

    # Final write (also covers the case where nothing matched, so the file
    # is still normalized/rewritten consistently).
    checkpoint()

    summary = {
        "year": year,
        "n_total": n_total,
        "n_already": n_already,
        "n_checked": n_checked,
        "n_matched": n_matched,
        "n_no_candidates": n_no_candidates,
        "n_below_threshold": n_below_threshold,
        "n_date_rejected": n_date_rejected,
    }
    print(f"=== QIP {year} summary: {summary} ===")
    return summary


def write_report(summaries, log_rows):
    matched_rows = [r for r in log_rows if r["status"] == "matched"]
    scores = [r["match_score"] for r in matched_rows]

    lines = []
    lines.append("# QIP arXiv ID Back-fill Report")
    lines.append("")
    lines.append(f"Generated: {datetime.now().isoformat(timespec='seconds')}")
    lines.append("")
    lines.append(
        "Method: arXiv API `ti:\"<title>\"` exact-phrase search (TeX/markup stripped), "
        "falling back to `all:<distinctive words>` when the phrase search returns no "
        "candidates. A match is accepted only if normalized-title similarity >= 0.90 "
        "(max of difflib ratio and a token-set-style score) AND the arXiv submission "
        "date falls in a plausible window for that QIP edition (Jan 1 two years before "
        "the conference through end of February of the conference year). No match was "
        "guessed; ambiguous/uncertain cases were left as `null`."
    )
    lines.append("")

    lines.append("## Counts per year")
    lines.append("")
    lines.append("| Year | Total talks | Already had ID | Checked | Matched | No candidates | Below threshold | Date-rejected |")
    lines.append("|---|---|---|---|---|---|---|---|")
    for s in summaries:
        lines.append(
            f"| {s['year']} | {s['n_total']} | {s['n_already']} | {s['n_checked']} | "
            f"{s['n_matched']} | {s['n_no_candidates']} | {s['n_below_threshold']} | {s['n_date_rejected']} |"
        )
    lines.append("")

    lines.append("## Score distribution (matched talks only)")
    lines.append("")
    if scores:
        buckets = Counter()
        for sc in scores:
            if sc >= 0.99:
                buckets["0.99-1.00"] += 1
            elif sc >= 0.95:
                buckets["0.95-0.99"] += 1
            elif sc >= 0.90:
                buckets["0.90-0.95"] += 1
            else:
                buckets["<0.90 (should not occur)"] += 1
        lines.append("| Score range | Count |")
        lines.append("|---|---|")
        for k in ["0.99-1.00", "0.95-0.99", "0.90-0.95", "<0.90 (should not occur)"]:
            if buckets.get(k):
                lines.append(f"| {k} | {buckets[k]} |")
        lines.append("")
        lines.append(
            f"n={len(scores)}, mean={sum(scores)/len(scores):.4f}, "
            f"min={min(scores):.4f}, max={max(scores):.4f}"
        )
    else:
        lines.append("No matches were made.")
    lines.append("")

    lines.append("## Non-matches breakdown")
    lines.append("")
    lines.append(
        "- `no_candidates`: neither the exact-phrase nor distinctive-words query "
        "returned any arXiv results.\n"
        "- `below_threshold`: candidates were returned but none reached the 0.90 "
        "title-similarity threshold.\n"
        "- `date_rejected`: a candidate passed the similarity threshold but its arXiv "
        "submission date fell outside the plausible window for that QIP edition "
        "(so it was treated as a likely different paper / preprint mismatch, or the "
        "match was rejected out of caution)."
    )
    lines.append("")

    lines.append("## Sample matches (for audit)")
    lines.append("")
    sample = matched_rows[:10] if len(matched_rows) >= 10 else matched_rows
    # Try to get a spread across years if possible.
    if len(matched_rows) > 10:
        by_year = {}
        for r in matched_rows:
            by_year.setdefault(r["year"], []).append(r)
        sample = []
        years = sorted(by_year)
        idx = 0
        while len(sample) < 10:
            y = years[idx % len(years)]
            bucket = by_year[y]
            if bucket:
                sample.append(bucket.pop(0))
            idx += 1
            if all(not by_year[y] for y in years):
                break

    lines.append("| Year | QIP title | Matched arXiv title | arXiv ID | Score |")
    lines.append("|---|---|---|---|---|")
    for r in sample:
        lines.append(
            f"| {r['year']} | {r['title']} | {r['matched_title']} | "
            f"[{r['arxiv_id']}](https://arxiv.org/abs/{r['arxiv_id']}) | {r['match_score']:.4f} |"
        )
    lines.append("")

    lines.append("## Full non-matched titles (for manual follow-up)")
    lines.append("")
    non_matched = [r for r in log_rows if r["status"] != "matched"]
    if non_matched:
        lines.append("| Year | Status | Title |")
        lines.append("|---|---|---|")
        for r in non_matched:
            lines.append(f"| {r['year']} | {r['status']} | {r['title']} |")
    else:
        lines.append("All talks were matched.")
    lines.append("")

    REPORT_PATH.write_text("\n".join(lines))
    print(f"\nReport written to {REPORT_PATH}")


def main():
    client = ArxivClient()

    print("[main] probing arXiv API before starting the full run...")
    if not client.probe():
        print(
            "[main] arXiv API probe failed (persistent rate-limit or outage). "
            "Aborting without touching the data files.",
            file=sys.stderr,
        )
        sys.exit(2)
    print("[main] probe OK; proceeding with full run.")

    summaries = []
    log_rows = []
    aborted = False
    for year, path in FILES.items():
        try:
            summary = process_file(client, year, path, log_rows)
        except CircuitBreakerTripped as e:
            print(f"[main] circuit breaker tripped: {e}", file=sys.stderr)
            aborted = True
            break
        summaries.append(summary)

    write_report(summaries, log_rows)

    # Print final summary for the caller.
    print("\n=== FINAL SUMMARY ===")
    for s in summaries:
        print(s)
    if aborted:
        print("[main] run was ABORTED early by the circuit breaker; see above.")
        sys.exit(3)


if __name__ == "__main__":
    main()
