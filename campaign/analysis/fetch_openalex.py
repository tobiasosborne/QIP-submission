#!/usr/bin/env python3
"""
fetch_openalex.py -- build an open-data proxy for "top quant-ph papers of
year N" using the OpenAlex API, for N in {2023, 2024, 2025}.

Method (see README.md in ../data/openalex/ for the full write-up):

  1. OpenAlex tags every work with up to ~3 topics (primary + secondary)
     from a hierarchical classification. Two topics cover
     quantum-information/computation theory closely:
       T10020  "Quantum Information and Cryptography"
       T10682  "Quantum Computing Algorithms and Architecture"
     We require ANY of a work's assigned topics (filter key `topics.id`,
     not `primary_topic.id`) to be one of these two. Restricting to
     *primary_topic* was tried first and rejected: spot-checking showed it
     has poor recall for Hamiltonian-complexity-flavoured quant-ph theory
     -- e.g. "An efficient and exact noncommutative quantum Gibbs sampler"
     (genuinely quant-ph) has primary_topic "Markov Chains and Monte Carlo
     Methods" (score 0.998) but ALSO carries "Quantum Computing Algorithms
     and Architecture" as a secondary topic at score 0.997 -- i.e. the
     classifier is nearly as confident about the quantum-computing label,
     it just isn't picked as *primary*. Matching on the full topics list
     recovers these papers while still requiring a genuine,
     model-assigned quantum-info/computing content match (this is not a
     free-text keyword filter -- OpenAlex's topic scores are why we trust
     it), which keeps the set theory-relevant (still excludes e.g. most
     general atomic/molecular quantum-optics experiment papers, whose
     topics don't include either T10020 or T10682 at all).

  2. We require the work to have *some* location hosted by the OpenAlex
     source "arXiv (Cornell University)" (id S4306400194). This is an
     *any-location* filter (locations.source.id), not primary_location,
     because OpenAlex frequently merges an arXiv preprint and its later
     journal version into a single work record with the *journal* as the
     primary_location and arXiv as a secondary location. Restricting to
     primary_location=arXiv would silently drop every paper that
     successfully got journal-published-and-merged -- i.e. most of the
     highest-impact papers -- and would badly undercount their citations
     (OpenAlex sometimes fails to merge, splitting citations between a
     preprint-only work-id and a published-version work-id). Requiring
     *any* arXiv location instead keeps the merged (fullest-citation)
     record while still guaranteeing an arXiv id is extractable.

  3. THE KEY WRINKLE: OpenAlex's `publication_year` field reflects the
     year of the *primary* location -- i.e. for a merged record, the
     journal's publication year, which regularly lags the arXiv posting
     year by 6-24 months for theory papers. A naive
     `filter=publication_year:2023,locations.source.id:<arXiv>` query
     therefore returns a mix of "posted to arXiv in 2023" AND "posted to
     arXiv years earlier, journal-published in 2023" papers -- confirmed
     by spot-checking (e.g. a 2021 arXiv id turned up under a
     publication_year:2024 query). That is NOT what "top quant-ph papers
     of year N" should mean for this project (a momentum/topic-trend
     proxy keyed to when a result actually became public).

     Fix: for target year N we query OpenAlex across a *window* of
     publication_year values {N, N+1, N+2} (publication lag is essentially
     always <= 2 years; the window is clipped to years that exist), pull
     a generous number of candidates per window sorted by
     cited_by_count:desc, and then in Python we parse the *true* posting
     year out of each work's own arXiv id (the "YYMM.NNNNN" prefix) and
     keep only works whose arXiv-id year == N. This uses OpenAlex only to
     get candidate works + citation counts; the year bucketing is done
     from the ground-truth arXiv id, not OpenAlex's `publication_year`.

  4. Within the filtered, deduped candidate pool for year N, sort by
     cited_by_count desc and keep the top ~100.

  5. Spot-check (spot_check_openalex.py) queries the arXiv API
     (export.arxiv.org/api/query?id_list=<id>) for 5 works per year spread
     across the rank list and prints <arxiv:primary_category>. Run BEFORE
     step 6 was added below, on the raw OpenAlex-topic-filtered list, this
     caught 2/15 samples (13%) that were NOT quant-ph on arXiv (primary
     category cond-mat.mes-hall / cond-mat.mtrl-sci -- experimental
     "quantum processor" / "quantum materials" hardware papers that share
     vocabulary with quantum computing but that arXiv itself classifies as
     condensed-matter physics, not quant-ph). That is a real limitation of
     OpenAlex's topic classifier as a quant-ph proxy.

  6. GROUND-TRUTH FILTER: given step 5 found real false positives, this
     script does not stop at the OpenAlex topic filter. For every
     candidate surviving steps 1-4 it makes a bulk call to the arXiv API
     itself (id_list=<comma-separated ids>, batched) and keeps ONLY works
     whose arxiv:primary_category is exactly "quant-ph". This makes arXiv
     -- not OpenAlex's topic model -- the final authority on "is this a
     quant-ph paper", while OpenAlex is still what supplies the candidate
     pool and the citation counts used for ranking. n_dropped_not_quant_ph
     in the output records how many candidates this step removed.

Usage:
    python3 fetch_openalex.py
    FETCH_OPENALEX_RESUME=0 python3 fetch_openalex.py   # force refetch every year

By default a year is SKIPPED (reused as-is) if its output file already
exists and was produced by this (arXiv-verified) pipeline -- set
FETCH_OPENALEX_RESUME=0 to force a full refetch (e.g. to refresh
citation counts on a later run).

Writes campaign/data/openalex/top_cited_<year>.json for year in
2023, 2024, 2025, plus prints a summary to stdout.
"""

import json
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

MAILTO = "tobias.j.osborne@gmail.com"
BASE = "https://api.openalex.org/works"
ARXIV_API = "https://export.arxiv.org/api/query"
ARXIV_NS = {"atom": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
ARXIV_SOURCE_ID = "S4306400194"  # "arXiv (Cornell University)"
TOPIC_IDS = ["T10020", "T10682"]  # Quantum Info & Crypto; Quantum Computing Algorithms & Architecture
TARGET_YEARS = [2023, 2024, 2025]
CANDIDATES_PER_WINDOW = 200  # per_page per OpenAlex request
PAGES_PER_WINDOW = 2         # cursor-paginate this many pages deep (=> up to 400/window)
TOP_N = 100
ARXIV_VERIFY_BATCH = 125     # ids per bulk arXiv id_list call. Testing showed
                             # export.arxiv.org rate-limits by REQUEST COUNT (not by
                             # id_list size or comma-vs-encoded shape -- distinct,
                             # uncached queries 429 regardless of whether they carry
                             # one id or ten once a short-window request budget is
                             # used up); the identical-repeated-id "successes" seen
                             # while debugging were edge-cache hits, not evidence
                             # single-id calls are exempt. So the right mitigation is
                             # to MINIMIZE THE NUMBER OF REQUESTS -- large batches,
                             # long spacing -- not to shrink batches.
ARXIV_VERIFY_CHUNK = 150     # verify candidates incrementally in chunks of this size
                             # (citation-sorted prefix first), stopping once TOP_N have
                             # passed the quant-ph check -- avoids needlessly verifying
                             # the whole (possibly 400+) candidate pool against arXiv.
ARXIV_BATCH_DELAY_S = 25     # delay between successive arXiv id_list batch calls

OUT_DIR = Path(__file__).resolve().parent.parent / "data" / "openalex"

ARXIV_ID_RE = re.compile(r"(\d{4}\.\d{4,5})(v\d+)?$")


def http_get_json(url, retries=5, sleep=1.5):
    last_err = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": f"qip-campaign-proxy ({MAILTO})"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as e:  # noqa: BLE001
            last_err = e
            time.sleep(sleep * (attempt + 1))
    raise RuntimeError(f"GET failed after {retries} retries: {url}\n{last_err}")


def build_filter(pub_year):
    topic_expr = "|".join(TOPIC_IDS)
    return (
        f"publication_year:{pub_year},"
        f"locations.source.id:{ARXIV_SOURCE_ID},"
        f"topics.id:{topic_expr}"
    )


def query_year_window(pub_year, per_page=CANDIDATES_PER_WINDOW, pages=PAGES_PER_WINDOW):
    """Fetch up to pages*per_page works for a single OpenAlex
    publication_year, sorted by cited_by_count desc (cursor-paginated),
    restricted to the arXiv-location + quant-info-theory-topic filter."""
    filt = build_filter(pub_year)
    base_params = {
        "filter": filt,
        "sort": "cited_by_count:desc",
        "per_page": str(per_page),
        "mailto": MAILTO,
    }
    first_url = BASE + "?" + urllib.parse.urlencode(base_params, safe=":,|")
    all_results = []
    cursor = "*"
    meta = {}
    for page_i in range(pages):
        params = dict(base_params, cursor=cursor)
        url = BASE + "?" + urllib.parse.urlencode(params, safe=":,|")
        data = http_get_json(url)
        results = data.get("results", [])
        meta = data.get("meta", {})
        all_results.extend(results)
        cursor = meta.get("next_cursor")
        if not results or not cursor:
            break
        time.sleep(0.15)
    return all_results, meta, first_url


def extract_arxiv_id(work):
    """Pull a bare arXiv id (e.g. '2405.08810', no version suffix) out of
    a work's locations / ids. Returns None if no arXiv id is findable."""
    # 1. Check the doi (OpenAlex mirrors arXiv DOIs as 10.48550/arxiv.XXXX)
    doi = (work.get("ids") or {}).get("doi") or ""
    m = re.search(r"10\.48550/arxiv\.(\d{4}\.\d{4,5})", doi, re.IGNORECASE)
    if m:
        return m.group(1)

    # 2. Scan locations for an arXiv-hosted landing page / pdf url
    candidates = []
    pl = work.get("primary_location")
    if pl:
        candidates.append(pl)
    candidates.extend(work.get("locations") or [])

    for loc in candidates:
        src = (loc or {}).get("source") or {}
        if src.get("id") != f"https://openalex.org/{ARXIV_SOURCE_ID}":
            continue
        for key in ("landing_page_url", "pdf_url"):
            u = (loc or {}).get(key) or ""
            m = ARXIV_ID_RE.search(u)
            if m:
                return m.group(1)
    return None


def arxiv_id_year(arxiv_id):
    """YYMM.NNNNN -> 20YY (new-style ids only; all our target years are
    post-2007 so this is safe)."""
    yy = int(arxiv_id[:2])
    return 2000 + yy


def fetch_arxiv_primary_categories(arxiv_ids, batch_size=ARXIV_VERIFY_BATCH):
    """Ground-truth check against arXiv itself: bulk-query
    export.arxiv.org/api/query?id_list=... and return {arxiv_id: primary_category}.
    Batches requests (arXiv's id_list accepts many comma-separated ids per
    call) and is polite (delay + retry/backoff) about arXiv's rate limits.

    NB: export.arxiv.org sits behind a Varnish edge cache and, in
    practice, throttles by raw REQUEST COUNT for distinct (uncached)
    queries -- not by id_list size, and (contrary to an early wrong
    hypothesis while debugging) not by literal-vs-percent-encoded comma
    shape either; apparent single-id "successes" during debugging were
    edge-cache hits on a repeated identical query, not evidence that
    request shape matters. So batches are kept LARGE (125 ids/request,
    ARXIV_VERIFY_BATCH) to minimize total request count, with generous
    spacing between requests (ARXIV_BATCH_DELAY_S) and exponential
    backoff on 429s. Critically, we do NOT let one stuck batch crash the
    whole run: after exhausting retries we log a warning and treat that
    batch's ids as "no arXiv record found" (they get dropped, and the
    incremental-chunk logic in fetch_year() will pull further candidates
    to compensate).
    """
    out = {}
    ids = list(arxiv_ids)
    for i in range(0, len(ids), batch_size):
        batch = ids[i:i + batch_size]
        encoded_ids = urllib.parse.quote(",".join(batch), safe="")
        url = f"{ARXIV_API}?id_list={encoded_ids}&max_results={len(batch)}"
        last_err = None
        xml_bytes = None
        for attempt in range(6):
            try:
                req = urllib.request.Request(
                    url, headers={"User-Agent": f"qip-campaign-proxy ({MAILTO})"}
                )
                with urllib.request.urlopen(req, timeout=60) as resp:
                    xml_bytes = resp.read()
                break
            except Exception as e:  # noqa: BLE001
                last_err = e
                backoff = min(30 * (2 ** attempt), 180)
                print(f"    arXiv API error ({e}); backing off {backoff}s "
                      f"(attempt {attempt + 1}/6)", file=sys.stderr)
                time.sleep(backoff)
        if xml_bytes is None:
            print(f"    WARNING: giving up on this batch of {len(batch)} ids after "
                  f"retries ({last_err}); treating as unverifiable and moving on",
                  file=sys.stderr)
            time.sleep(ARXIV_BATCH_DELAY_S)
            continue

        root = ET.fromstring(xml_bytes)
        for entry in root.findall("atom:entry", ARXIV_NS):
            id_url = entry.find("atom:id", ARXIV_NS).text  # .../abs/2312.03982v2
            raw_id = id_url.rsplit("/", 1)[-1]
            base_id = re.sub(r"v\d+$", "", raw_id)
            primary = entry.find("arxiv:primary_category", ARXIV_NS)
            out[base_id] = primary.get("term") if primary is not None else None
        print(f"    arXiv verify batch {i // batch_size + 1}: "
              f"{len(batch)} ids -> {len(out)} categorized so far", file=sys.stderr)
        time.sleep(ARXIV_BATCH_DELAY_S)  # arXiv API politeness
    return out


def first_author_et_al(work):
    authorships = work.get("authorships") or []
    if not authorships:
        return "(no listed authors)"
    first = authorships[0].get("author", {}).get("display_name", "?")
    if len(authorships) > 1:
        return f"{first} et al."
    return first


def fetch_year(target_year):
    windows = [y for y in (target_year, target_year + 1, target_year + 2) if y <= 2026]
    pool = {}  # openalex_id -> work record
    query_urls = []
    for wy in windows:
        results, meta, url = query_year_window(wy)
        query_urls.append((wy, url, meta.get("count")))
        print(f"  [{target_year}] window pub_year={wy}: OpenAlex reports "
              f"{meta.get('count')} total matches, fetched {len(results)}", file=sys.stderr)
        for w in results:
            pool[w["id"]] = w
        time.sleep(0.2)  # be polite

    # Filter to works whose *actual* arXiv-id year equals target_year.
    kept = []
    dropped_no_id = 0
    dropped_wrong_year = 0
    for w in pool.values():
        aid = extract_arxiv_id(w)
        if aid is None:
            dropped_no_id += 1
            continue
        if arxiv_id_year(aid) != target_year:
            dropped_wrong_year += 1
            continue
        kept.append((w, aid))

    kept.sort(key=lambda pair: pair[0].get("cited_by_count", 0), reverse=True)

    print(f"  [{target_year}] pool={len(pool)} kept(arxiv-year match, has id)={len(kept)} "
          f"dropped_no_arxiv_id={dropped_no_id} dropped_wrong_year={dropped_wrong_year}",
          file=sys.stderr)

    # Ground-truth quant-ph filter: ask arXiv itself for primary_category.
    # Walk the citation-sorted candidate list in chunks, stopping as soon
    # as we have TOP_N verified quant-ph works (avoids needlessly
    # verifying the whole -- possibly 400+ -- candidate pool against the
    # arXiv API when we only need ~100).
    verified = []
    dropped_not_quant_ph = 0
    dropped_no_arxiv_record = 0
    n_verified_total = 0
    for chunk_start in range(0, len(kept), ARXIV_VERIFY_CHUNK):
        if len(verified) >= TOP_N:
            break
        chunk = kept[chunk_start:chunk_start + ARXIV_VERIFY_CHUNK]
        print(f"  [{target_year}] verifying primary_category==quant-ph against arXiv API "
              f"for candidates {chunk_start}..{chunk_start + len(chunk)} of {len(kept)} "
              f"(have {len(verified)}/{TOP_N} verified so far)...", file=sys.stderr)
        cat_by_id = fetch_arxiv_primary_categories([aid for _, aid in chunk])
        n_verified_total += len(chunk)
        for w, aid in chunk:
            cat = cat_by_id.get(aid)
            if cat is None:
                dropped_no_arxiv_record += 1
                continue
            if cat != "quant-ph":
                dropped_not_quant_ph += 1
                continue
            verified.append((w, aid))

    top = verified[:TOP_N]

    print(f"  [{target_year}] verified quant-ph(primary)={len(verified)} "
          f"dropped_not_quant_ph={dropped_not_quant_ph} "
          f"dropped_no_arxiv_record={dropped_no_arxiv_record} "
          f"-> writing top {len(top)}", file=sys.stderr)

    papers = []
    for rank, (w, aid) in enumerate(top, start=1):
        papers.append({
            "rank": rank,
            "arxiv_id": aid,
            "openalex_id": w.get("id"),
            "title": w.get("title"),
            "first_author_et_al": first_author_et_al(w),
            "cited_by_count": w.get("cited_by_count", 0),
            "publication_date": w.get("publication_date"),
            "openalex_publication_year": w.get("publication_year"),
        })

    query_url_template = (
        "https://api.openalex.org/works?filter=publication_year:{WINDOW_YEAR},"
        f"locations.source.id:{ARXIV_SOURCE_ID},"
        f"topics.id:{'|'.join(TOPIC_IDS)}"
        "&sort=cited_by_count:desc&per_page=200&mailto=" + MAILTO
        + "  (queried for WINDOW_YEAR in {N, N+1, N+2}∩[..2026], cursor-paginated up to "
        f"{PAGES_PER_WINDOW} pages/window; results kept only if the work's OWN arXiv-id "
        "year == N, AND its arXiv primary_category (fetched from "
        "export.arxiv.org/api/query?id_list=...) == 'quant-ph' -- see README.md)"
    )

    out = {
        "year": target_year,
        "method": "OpenAlex works with ANY assigned topic (topics.id, not just "
                  "primary_topic) in {T10020, T10682} (Quantum Information and "
                  "Cryptography; Quantum Computing Algorithms and Architecture) AND "
                  "having an arXiv-hosted location, queried across publication_year "
                  "windows {N..N+2}, re-bucketed into year N using the arXiv id's own "
                  "YYMM year (not OpenAlex publication_year), THEN ground-truth-filtered "
                  "to arxiv:primary_category=='quant-ph' via the arXiv API itself, "
                  "sorted by cited_by_count desc.",
        "query_url_template": query_url_template,
        "windows_queried": [{"pub_year": wy, "openalex_reported_count": cnt, "url": u} for wy, u, cnt in query_urls],
        "n_papers": len(papers),
        "n_dropped_no_arxiv_id": dropped_no_id,
        "n_dropped_wrong_arxiv_year": dropped_wrong_year,
        "n_dropped_not_quant_ph_on_arxiv": dropped_not_quant_ph,
        "n_dropped_no_arxiv_record_found": dropped_no_arxiv_record,
        "n_candidates_after_year_filter": len(kept),
        "n_candidates_checked_against_arxiv_api": n_verified_total,
        "fetched_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "papers": papers,
    }
    return out


def main():
    import os
    resume = os.environ.get("FETCH_OPENALEX_RESUME", "1") != "0"
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    summary = []
    for year in TARGET_YEARS:
        out_path = OUT_DIR / f"top_cited_{year}.json"
        if resume and out_path.exists():
            try:
                existing = json.loads(out_path.read_text())
            except Exception:  # noqa: BLE001
                existing = {}
            if (existing.get("n_dropped_not_quant_ph_on_arxiv") is not None
                    and existing.get("n_papers", 0) >= 1):
                print(f"Year {year}: reusing existing {out_path} "
                      f"({existing['n_papers']} papers, already arXiv-verified) "
                      f"-- set FETCH_OPENALEX_RESUME=0 to force refetch.", file=sys.stderr)
                summary.append((year, existing['n_papers']))
                continue
        print(f"Fetching year {year} ...", file=sys.stderr)
        result = fetch_year(year)
        out_path.write_text(json.dumps(result, indent=2, ensure_ascii=False))
        print(f"  wrote {out_path} ({result['n_papers']} papers)", file=sys.stderr)
        summary.append((year, result['n_papers']))

    print("\n=== SUMMARY ===")
    for year, n in summary:
        print(f"{year}: {n} papers")


if __name__ == "__main__":
    main()
