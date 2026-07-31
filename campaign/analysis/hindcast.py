#!/usr/bin/env python3
"""
!!! SUPERSEDED -- DO NOT RUN. Superseded by hindcast_v2.py (2026-07-31). !!!

This v1 script produced the "NOT_TESTABLE" verdict. That verdict was a
data-availability artefact, not a finding: at the time it ran, data/qip_talks/
contained only qip_2022.json and qip_2026.json. All six QIP years (2021-2026)
are now present, 2025/2026 with back-filled arXiv ids, and an OpenAlex citation
proxy covers 2023-2025. hindcast_v2.py runs all four now-testable lag+1 pairs
and OVERWRITES analysis/hindcast.{json,md}; running this file again would clobber
them with the withdrawn v1 result.

Kept only for provenance and because its matcher calibration (token_set_ratio
>= 0.75 AND token-set Jaccard >= 0.50) is reused verbatim by v2. v1 outputs are
archived as hindcast_v1.md.bak / hindcast_v1.json.bak.
"""
"""
hindcast.py -- Hindcast test of the predictor:

    "Papers that are top-scited on SciRate (quant-ph) in year N are strongly
     enriched among QIP year N+1 accepted talks."

Method
------
For each pair (SciRate year N, QIP year N+1) for which BOTH sides have data:
  * match SciRate papers to QIP talks by
      (a) exact arXiv id, when both sides carry one;
      (b) fuzzy title match: normalize -> token-set ratio built on difflib,
          threshold 0.75; all matches in a near-threshold band are dumped for
          human audit.
  * compute hit rate P(appears as a QIP N+1 talk | top-K SciRate year N) for
    K = 25, 50, 100; compare against stated base rates; report enrichment;
    report how the hit rate varies with scite rank.
  * timing check: QIP N+1 submissions are (roughly) arXiv papers from
    Feb(N)..Sep(N); verify against the arXiv yymm of matched papers, and
    against the arXiv-month distribution of each SciRate list.

Off-lag pairs (lag != +1) are also evaluated as controls / placebos, and are
labelled as such. They are NOT evidence for or against the hypothesis.

Outputs: analysis/hindcast.json, analysis/hindcast.md
"""

import json
import os
import re
import random
import difflib
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCIRATE_DIR = os.path.join(ROOT, "data", "scirate")
QIP_DIR = os.path.join(ROOT, "data", "qip_talks")
OUT_DIR = os.path.join(ROOT, "analysis")

FUZZY_THRESHOLD = 0.75      # as specified in the brief, on token-set ratio
JACCARD_GUARD = 0.50        # added after calibration (see calibrate()); kills subset-inflation
AUDIT_BAND = (0.60, 0.92)   # near-threshold matches printed for eyeballing

# --- base-rate assumptions (stated explicitly, both reported) ----------------
# (A) "plausible submission pool" base rate, as specified in the task brief:
#     QIP accepts ~100-160 talks out of ~1000+ plausible submissions.
BASE_RATE_SUBMISSION_POOL = 0.10
# (B) "all quant-ph" base rate: arXiv quant-ph receives roughly 1.4k-1.7k new
#     submissions/month in 2023-2026, i.e. ~17,000-20,000 per calendar year;
#     QIP accepts ~150 papers. 150/18000 ~= 0.008.
BASE_RATE_ALL_QUANTPH = 0.008

STOPWORDS = {
    "a", "an", "the", "of", "for", "and", "with", "in", "on", "to", "from",
    "via", "by", "is", "are", "its",
}


# --------------------------------------------------------------------------
# title normalization + token-set ratio
# --------------------------------------------------------------------------
def normalize_title(t):
    if not t:
        return ""
    s = t.lower()
    s = re.sub(r"\$[^$]*\$", " ", s)          # strip inline latex
    s = re.sub(r"\\[a-z]+\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\[a-z]+", " ", s)
    s = s.replace("-", " ").replace("_", " ")
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def tokens(t):
    return [w for w in normalize_title(t).split() if w not in STOPWORDS]


def _ratio(a, b):
    return difflib.SequenceMatcher(None, a, b).ratio()


def token_set_ratio(t1, t2):
    """fuzzywuzzy-style token_set_ratio implemented on difflib."""
    s1, s2 = set(tokens(t1)), set(tokens(t2))
    if not s1 or not s2:
        return 0.0
    inter = sorted(s1 & s2)
    rest1 = sorted(s1 - s2)
    rest2 = sorted(s2 - s1)
    a = " ".join(inter)
    b = " ".join(inter + rest1)
    c = " ".join(inter + rest2)
    return max(_ratio(a, b), _ratio(a, c), _ratio(b, c))


def token_sort_ratio(t1, t2):
    return _ratio(" ".join(sorted(tokens(t1))), " ".join(sorted(tokens(t2))))


def jaccard(t1, t2):
    s1, s2 = set(tokens(t1)), set(tokens(t2))
    if not (s1 | s2):
        return 0.0
    return len(s1 & s2) / len(s1 | s2)


def score_all(t1, t2):
    """All similarity channels for a title pair.

    token_set_ratio is the metric the brief specifies, but on its own it is
    badly over-generous: it compares the shared-token string against
    shared+leftover, so a short generic title that is a token-subset of a long
    one scores ~1.0 (e.g. "Computational Entanglement Theory" vs "Entanglement
    theory with limited computational resources" -> 1.000). Jaccard on the
    token sets is symmetric and is the guard that fixes this; calibrate()
    measures how much.
    """
    return {
        "token_set_ratio": token_set_ratio(t1, t2),
        "token_sort_ratio": token_sort_ratio(t1, t2),
        "jaccard": jaccard(t1, t2),
        "plain_ratio": _ratio(normalize_title(t1), normalize_title(t2)),
    }


def is_hit_naive(sc):
    """The rule exactly as the brief specifies it."""
    return sc["token_set_ratio"] >= FUZZY_THRESHOLD


def is_hit_calibrated(sc):
    """Brief's rule + symmetric-overlap guard."""
    return sc["token_set_ratio"] >= FUZZY_THRESHOLD and sc["jaccard"] >= JACCARD_GUARD


# --------------------------------------------------------------------------
# arXiv id helpers
# --------------------------------------------------------------------------
def clean_arxiv(aid):
    if not aid:
        return None
    a = str(aid).strip().lower()
    a = a.replace("arxiv:", "")
    a = re.sub(r"v\d+$", "", a)
    m = re.search(r"(\d{4}\.\d{4,5})", a)
    return m.group(1) if m else None


def arxiv_yymm(aid):
    a = clean_arxiv(aid)
    if not a:
        return None
    yy, mm = int(a[:2]), int(a[2:4])
    return 2000 + yy, mm


# --------------------------------------------------------------------------
# loading
# --------------------------------------------------------------------------
def load_scirate():
    out = {}
    for fn in sorted(os.listdir(SCIRATE_DIR)):
        m = re.match(r"top_(\d{4})(ytd)?\.json$", fn)
        if not m:
            continue
        year = int(m.group(1))
        d = json.load(open(os.path.join(SCIRATE_DIR, fn)))
        papers = d.get("papers") or []
        for i, p in enumerate(papers):
            p["_rank"] = p.get("rank", i + 1)
            p["_arxiv"] = clean_arxiv(p.get("arxiv_id"))
        out[year] = {
            "file": fn,
            "period": d.get("period"),
            "n_papers": len(papers),
            "papers": papers,
            "notes_head": (d.get("notes") or "")[:400],
            "ytd": bool(m.group(2)),
        }
    return out


def load_qip():
    out = {}
    for fn in sorted(os.listdir(QIP_DIR)):
        m = re.match(r"qip_(\d{4})\.json$", fn)
        if not m:
            continue
        year = int(m.group(1))
        d = json.load(open(os.path.join(QIP_DIR, fn)))
        talks = d.get("talks") or []
        for t in talks:
            t["_arxiv"] = clean_arxiv(t.get("arxiv_id"))
        out[year] = {
            "file": fn,
            "n_talks": len(talks),
            "n_talks_with_arxiv": sum(1 for t in talks if t["_arxiv"]),
            "n_merged": sum(1 for t in talks if "merged" in (t.get("type") or "").lower()),
            "talks": talks,
            "notes_head": (d.get("notes") or "")[:400],
        }
    return out


# --------------------------------------------------------------------------
# matching
# --------------------------------------------------------------------------
def match_pair(scirate_entry, qip_entry):
    papers = scirate_entry["papers"]
    talks = qip_entry["talks"]
    talk_by_arxiv = {t["_arxiv"]: t for t in talks if t["_arxiv"]}

    results = []
    for p in papers:
        if p["_arxiv"] and p["_arxiv"] in talk_by_arxiv:
            best = talk_by_arxiv[p["_arxiv"]]
            sc = {"token_set_ratio": 1.0, "token_sort_ratio": 1.0,
                  "jaccard": 1.0, "plain_ratio": 1.0}
            method = "arxiv_id"
        else:
            best, sc = None, None
            for t in talks:
                s = score_all(p.get("title", ""), t.get("title", ""))
                if sc is None or s["token_set_ratio"] > sc["token_set_ratio"]:
                    sc, best = s, t
            method = "fuzzy_title"

        results.append({
            "rank": p["_rank"],
            "scirate_title": p.get("title"),
            "scirate_arxiv": p.get("arxiv_id"),
            "scites": p.get("scites"),
            "best_talk_title": best.get("title") if best else None,
            "best_talk_type": best.get("type") if best else None,
            "best_talk_arxiv": best.get("arxiv_id") if best else None,
            "match_method": method,
            "token_set_ratio": round(sc["token_set_ratio"], 4),
            "token_sort_ratio": round(sc["token_sort_ratio"], 4),
            "jaccard": round(sc["jaccard"], 4),
            "plain_ratio": round(sc["plain_ratio"], 4),
            "is_hit": bool(is_hit_calibrated(sc)),
            "is_hit_naive_brief_rule": bool(is_hit_naive(sc)),
        })
    return results


# --------------------------------------------------------------------------
# threshold calibration: how good is the fuzzy matcher, actually?
# --------------------------------------------------------------------------
def calibrate(qip, scirate, seed=0):
    """Estimate recall and false-positive rate of the title-matching rules.

    POSITIVES (synthetic): real QIP talk titles perturbed in the ways an arXiv
    title genuinely differs from the conference-program version of the same
    paper -- subtitle after a colon dropped, leading article dropped, case
    change, one word dropped, tail truncated. The true match is known.

    NEGATIVES (real): every SciRate paper matched against a QIP talk list at a
    lag where a true match is essentially impossible (SciRate 2023 vs QIP 2022
    = papers postdating the conference; SciRate 2026 vs QIP 2022/2026 = papers
    posted after acceptance). Any "hit" here is a false positive.

    There is no natural positive control in this dataset (no arXiv id appears
    on both a SciRate list and a QIP list), which is itself worth stating.
    """
    rng = random.Random(seed)
    talk_titles = []
    for q in qip.values():
        talk_titles += [t.get("title", "") for t in q["talks"] if t.get("title")]

    def perturb(t):
        mode = rng.choice(["colon", "article", "case", "word", "trunc", "none"])
        w = t.split()
        if mode == "colon" and ":" in t:
            return t.split(":")[0]
        if mode == "article":
            return re.sub(r"^(A|An|The)\s+", "", t)
        if mode == "case":
            return t.lower()
        if mode == "word" and len(w) > 4:
            i = rng.randrange(len(w))
            return " ".join(w[:i] + w[i + 1:])
        if mode == "trunc" and len(w) > 6:
            return " ".join(w[:max(4, int(len(w) * 0.75))])
        return t

    pos = []
    for q in qip.values():
        titles = [t.get("title", "") for t in q["talks"] if t.get("title")]
        for t in titles:
            pos.append(score_all(perturb(t), t))

    neg = []
    neg_examples = []
    for sy, s in scirate.items():
        if s["n_papers"] == 0:
            continue
        for qy, q in qip.items():
            if q["n_talks"] == 0 or (qy - sy) == 1:
                continue  # exclude any real lag+1 pair from the negative set
            for p in s["papers"]:
                best, sc = None, None
                for t in q["talks"]:
                    x = score_all(p.get("title", ""), t.get("title", ""))
                    if sc is None or x["token_set_ratio"] > sc["token_set_ratio"]:
                        sc, best = x, t
                neg.append(sc)
                if is_hit_naive(sc):
                    neg_examples.append({
                        "scirate_year": sy, "qip_year": qy,
                        "scirate_title": p.get("title"),
                        "spurious_talk_title": best.get("title"),
                        "token_set_ratio": round(sc["token_set_ratio"], 3),
                        "jaccard": round(sc["jaccard"], 3),
                        "survives_calibrated_rule": bool(is_hit_calibrated(sc)),
                    })

    def rate(items, fn):
        return round(sum(1 for x in items if fn(x)) / len(items), 4) if items else None

    grid = []
    for tsr in (0.75, 0.80, 0.85):
        for jg in (0.0, 0.4, 0.5, 0.6, 0.7):
            f = lambda x, a=tsr, b=jg: x["token_set_ratio"] >= a and x["jaccard"] >= b
            grid.append({"token_set_ratio_min": tsr, "jaccard_min": jg,
                         "recall_on_synthetic_positives": rate(pos, f),
                         "false_positive_rate_per_paper": rate(neg, f)})

    return {
        "n_synthetic_positives": len(pos),
        "n_real_negatives": len(neg),
        "negative_construction": "SciRate papers x QIP talk lists at impossible lags (excludes any lag+1 pair)",
        "naive_brief_rule": {
            "rule": f"token_set_ratio >= {FUZZY_THRESHOLD}",
            "recall": rate(pos, is_hit_naive),
            "false_positive_rate_per_paper": rate(neg, is_hit_naive),
        },
        "calibrated_rule": {
            "rule": f"token_set_ratio >= {FUZZY_THRESHOLD} AND jaccard >= {JACCARD_GUARD}",
            "recall": rate(pos, is_hit_calibrated),
            "false_positive_rate_per_paper": rate(neg, is_hit_calibrated),
        },
        "threshold_grid": grid,
        "spurious_matches_admitted_by_naive_rule": sorted(
            neg_examples, key=lambda x: -x["token_set_ratio"]),
        "no_natural_positive_control": (
            "No arXiv id occurs on both a SciRate list and a QIP talk list in this dataset, "
            "so recall could only be estimated synthetically."),
    }


def hit_rate_stats(results, fp_rate=None, ks=(10, 25, 50, 100)):
    n = len(results)
    by_rank = sorted(results, key=lambda r: r["rank"])
    out = {}
    for k in ks:
        sub = [r for r in by_rank if r["rank"] <= k]
        if not sub:
            out[f"top{k}"] = {"n_papers_available": 0, "hits": 0, "hit_rate": None,
                              "note": "no papers at this depth"}
            continue
        hits = sum(1 for r in sub if r["is_hit"])
        naive_hits = sum(1 for r in sub if r["is_hit_naive_brief_rule"])
        hr = hits / len(sub)
        entry = {
            "n_papers_available": len(sub),
            "requested_K": k,
            "truncated": len(sub) < k,
            "hits": hits,
            "hits_naive_brief_rule": naive_hits,
            "hit_rate": round(hr, 4),
            "hit_rate_naive_brief_rule": round(naive_hits / len(sub), 4),
            "enrichment_vs_submission_pool": round(hr / BASE_RATE_SUBMISSION_POOL, 3),
            "enrichment_vs_all_quantph": round(hr / BASE_RATE_ALL_QUANTPH, 3),
        }
        if fp_rate is not None:
            entry["hit_rate_fp_corrected"] = round(max(0.0, hr - fp_rate), 4)
            entry["expected_spurious_hits"] = round(fp_rate * len(sub), 2)
        out[f"top{k}"] = entry
    # rank strata
    strata = {}
    for lo, hi in [(1, 10), (11, 25), (26, 50), (51, 100)]:
        sub = [r for r in by_rank if lo <= r["rank"] <= hi]
        if not sub:
            strata[f"{lo}-{hi}"] = {"n": 0, "hits": 0, "hit_rate": None}
        else:
            hits = sum(1 for r in sub if r["is_hit"])
            strata[f"{lo}-{hi}"] = {"n": len(sub), "hits": hits,
                                    "hit_rate": round(hits / len(sub), 4)}
    out["_rank_strata"] = strata
    out["_n_papers_total"] = n
    return out


def month_histogram(papers):
    c = Counter()
    for p in papers:
        ym = arxiv_yymm(p.get("arxiv_id"))
        if ym:
            c[f"{ym[0]}-{ym[1]:02d}"] = c.get(f"{ym[0]}-{ym[1]:02d}", 0) + 1
    return dict(sorted(c.items()))


def timing_check(scirate_year, papers):
    """Fraction of the SciRate year-N list posted in the nominal QIP N+1
    submission window Feb(N)..Sep(N)."""
    inwin = tot = 0
    for p in papers:
        ym = arxiv_yymm(p.get("arxiv_id"))
        if not ym:
            continue
        tot += 1
        y, m = ym
        if y == scirate_year and 2 <= m <= 9:
            inwin += 1
    return {
        "n_with_arxiv_date": tot,
        "n_in_Feb_Sep_of_year_N": inwin,
        "frac_in_window": round(inwin / tot, 4) if tot else None,
        "window": f"{scirate_year}-02 .. {scirate_year}-09",
    }


# --------------------------------------------------------------------------
def main():
    scirate = load_scirate()
    qip = load_qip()

    report = {
        "generated_for": "QIP hindcast: are top-scited SciRate year-N papers enriched among QIP N+1 talks?",
        "method": {
            "fuzzy_threshold": FUZZY_THRESHOLD,
            "jaccard_guard": JACCARD_GUARD,
            "fuzzy_metric": "token_set_ratio built on difflib.SequenceMatcher over normalized, stopword-stripped title tokens",
            "headline_rule": f"token_set_ratio >= {FUZZY_THRESHOLD} AND jaccard >= {JACCARD_GUARD}",
            "brief_specified_rule": f"token_set_ratio >= {FUZZY_THRESHOLD} (reported alongside; calibration shows it is unusable)",
            "exact_match": "arXiv id (version-stripped) when present on both sides",
            "audit_band": list(AUDIT_BAND),
        },
        "base_rate_assumptions": {
            "submission_pool": {
                "value": BASE_RATE_SUBMISSION_POOL,
                "assumption": "QIP accepts ~100-160 talks from ~1000+ plausible submissions => ~10% acceptance among papers that actually get submitted.",
            },
            "all_quantph": {
                "value": BASE_RATE_ALL_QUANTPH,
                "assumption": "arXiv quant-ph posts ~17k-20k papers/yr; QIP accepts ~150 => ~0.8% of all quant-ph papers of a given year become a QIP talk.",
            },
        },
        "data_inventory": {
            "scirate": {str(y): {k: v for k, v in e.items() if k != "papers"} for y, e in scirate.items()},
            "qip": {str(y): {k: v for k, v in e.items() if k != "talks"} for y, e in qip.items()},
        },
        "pairs": {},
        "requested_pairs_status": {},
        "controls": {},
    }

    # ---- the three pairs the brief asks for -------------------------------
    requested = [(2023, 2024), (2024, 2025), (2025, 2026)]
    testable = []
    for sy, qy in requested:
        s = scirate.get(sy)
        q = qip.get(qy)
        status = {
            "scirate_file_present": bool(s),
            "scirate_n_papers": s["n_papers"] if s else 0,
            "qip_file_present": bool(q),
            "qip_n_talks": q["n_talks"] if q else 0,
        }
        if s and q and s["n_papers"] > 0 and q["n_talks"] > 0:
            status["testable"] = True
            testable.append((sy, qy))
        else:
            status["testable"] = False
            why = []
            if not s:
                why.append(f"no data/scirate/top_{sy}.json")
            elif s["n_papers"] == 0:
                why.append(f"top_{sy}.json exists but contains 0 papers (SciRate blocked ClaudeBot / no Wayback capture)")
            if not q:
                why.append(f"no data/qip_talks/qip_{qy}.json")
            elif q["n_talks"] == 0:
                why.append(f"qip_{qy}.json contains 0 talks")
            status["reason_not_testable"] = "; ".join(why)
        report["requested_pairs_status"][f"{sy}->{qy}"] = status

    # ---- calibrate the matcher before trusting any hit rate --------------
    cal = calibrate(qip, scirate)
    report["matcher_calibration"] = cal
    fp_rate = cal["calibrated_rule"]["false_positive_rate_per_paper"]

    # ---- evaluate every (scirate, qip) combination that has data ----------
    for sy, s in sorted(scirate.items()):
        if s["n_papers"] == 0:
            continue
        for qy, q in sorted(qip.items()):
            if q["n_talks"] == 0:
                continue
            lag = qy - sy
            res = match_pair(s, q)
            hits = [r for r in res if r["is_hit"]]
            audit = sorted(
                [r for r in res if AUDIT_BAND[0] <= r["token_set_ratio"] <= AUDIT_BAND[1]],
                key=lambda r: -r["token_set_ratio"],
            )
            key = f"scirate{sy}_x_qip{qy}"
            block = {
                "scirate_year": sy,
                "qip_year": qy,
                "lag_years": lag,
                "is_requested_lag_plus1": lag == 1,
                "role": ("primary hindcast test" if lag == 1
                         else "off-lag control (NOT evidence about the hypothesis)"),
                "n_scirate_papers": s["n_papers"],
                "n_qip_talks": q["n_talks"],
                "n_qip_talks_with_arxiv_id": q["n_talks_with_arxiv"],
                "n_matches_at_threshold": len(hits),
                "n_matches_naive_brief_rule": sum(1 for r in res if r["is_hit_naive_brief_rule"]),
                "matched_pairs": [
                    {kk: r[kk] for kk in ("rank", "scirate_title", "scirate_arxiv", "scites",
                                          "best_talk_title", "best_talk_type", "match_method",
                                          "token_set_ratio", "jaccard", "plain_ratio")}
                    for r in sorted(hits, key=lambda r: r["rank"])
                ],
                "near_threshold_audit_list": [
                    {kk: r[kk] for kk in ("rank", "scirate_title", "best_talk_title",
                                          "token_set_ratio", "jaccard", "plain_ratio",
                                          "is_hit", "is_hit_naive_brief_rule")}
                    for r in audit[:40]
                ],
                "hit_rates": hit_rate_stats(res, fp_rate=fp_rate),
                "best_scores_top10": [
                    {"rank": r["rank"], "token_set_ratio": r["token_set_ratio"],
                     "scirate_title": r["scirate_title"], "best_talk_title": r["best_talk_title"]}
                    for r in sorted(res, key=lambda r: r["rank"])[:10]
                ],
            }
            if lag == 1:
                report["pairs"][key] = block
            else:
                report["controls"][key] = block

    # ---- timing evidence --------------------------------------------------
    timing = {}
    for sy, s in sorted(scirate.items()):
        if s["n_papers"] == 0:
            continue
        timing[str(sy)] = {
            "arxiv_month_histogram": month_histogram(s["papers"]),
            "qip_submission_window_check": timing_check(sy, s["papers"]),
            "note": ("SciRate year-N top lists are dominated by papers posted in year N; "
                     "the nominal QIP N+1 submission window is ~Feb(N)..Sep(N), so a paper "
                     "posted Oct-Dec of year N is typically too late for QIP N+1 and would "
                     "compete for QIP N+2. This mechanically caps the achievable hit rate."),
        }
    report["timing"] = timing

    report["verdict"] = build_verdict(report, testable)

    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "hindcast.json"), "w") as f:
        json.dump(report, f, indent=2)

    write_md(report, testable)
    print(json.dumps({
        "testable_requested_pairs": [f"{a}->{b}" for a, b in testable],
        "requested_pairs_status": report["requested_pairs_status"],
        "controls_run": list(report["controls"].keys()),
    }, indent=2))


def build_verdict(report, testable):
    if testable:
        return {"status": "TESTED", "testable_pairs": [f"{a}->{b}" for a, b in testable]}
    return {
        "status": "NOT_TESTABLE",
        "summary": ("None of the three requested (SciRate N -> QIP N+1) pairs has data on both "
                    "sides. SciRate top_2024.json and top_2025.json contain zero papers (the "
                    "collection sessions were blocked by scirate.com's Cloudflare challenge and "
                    "an explicit robots.txt Disallow for ClaudeBot, and the /top endpoint has "
                    "never been captured by the Wayback Machine). QIP talk lists exist only for "
                    "2022 and 2026 -- there is no qip_2024.json or qip_2025.json. The one year "
                    "with a usable SciRate list (2023, 41 papers) would need QIP 2024, which is "
                    "absent; the one QIP list from the right era (2026) would need SciRate 2025, "
                    "which is empty. The hypothesis is therefore neither confirmed nor refuted "
                    "by this dataset."),
        "what_would_make_it_testable": [
            "data/qip_talks/qip_2024.json (would pair with the existing 41-paper SciRate 2023 list -> a real, if small, lag+1 test)",
            "a non-empty data/scirate/top_2025.json (would pair with the existing 158-talk QIP 2026 list -> the strongest available test)",
            "arXiv ids back-filled onto QIP 2026 talks (currently 0/158), which would let exact-id matching replace fuzzy title matching",
        ],
    }


def trunc(s, n):
    s = (s or "").replace("|", "\\|")
    return s if len(s) <= n else s[:n - 1] + "…"


def write_md(report, testable):
    L = []
    A = L.append
    A("# Hindcast: are top-scited SciRate year-N quant-ph papers enriched among QIP N+1 talks?\n")
    A("**Bottom line: the hypothesis could not be tested.** Not one of the three requested "
      "(SciRate N -> QIP N+1) pairs has data on both sides. What follows documents exactly "
      "what is missing, what was computable, and what the off-lag controls show.\n")

    A("## 1. Data inventory\n")
    A("### SciRate top-scited lists\n")
    A("| file | period | papers usable |")
    A("|---|---|---|")
    for y, e in sorted(report["data_inventory"]["scirate"].items()):
        A(f"| `{e['file']}` | {e['period']} | **{e['n_papers']}** |")
    A("")
    A("`top_2024.json` and `top_2025.json` are *present but empty*: both collection sessions hit "
      "scirate.com's Cloudflare managed challenge, found that robots.txt explicitly `Disallow`s "
      "`ClaudeBot`, declined to keep evading it, and found that the `/top` endpoint has never been "
      "captured by the Wayback Machine. `top_2023.json` (41 papers) comes from a single archived "
      "quant-ph page snapshotted 2024-02-29, so its window is really ~Mar-2023..Feb-2024 and "
      "Jan/Feb-2023 papers are under-represented. `top_2026ytd.json` (66 papers) is **not a "
      "year-to-date ranking at all**: its two sources are single Wayback snapshots of the *recent* "
      "quant-ph listing taken 2026-02-06 and 2026-04-02, so it is really two short-window top "
      "lists concatenated. Its arXiv months are exclusively 2026-02 and 2026-04 (section 6), which "
      "is a fingerprint of the sampling, not of the field.\n")

    A("### QIP accepted-talk lists\n")
    A("| file | talks | with arXiv id | merged-talk entries |")
    A("|---|---|---|---|")
    for y, e in sorted(report["data_inventory"]["qip"].items()):
        A(f"| `{e['file']}` | {e['n_talks']} | {e['n_talks_with_arxiv']} | {e['n_merged']} |")
    A("")
    A("The brief assumed QIP talk lists for 2021-2026. Only **2022 and 2026** exist on disk. "
      "QIP 2026 has **0/158** arXiv ids (the source accepted-papers page is plain text with no "
      "links), so every match against it must be fuzzy-title-only.\n")

    A("## 2. Requested pairs: status\n")
    A("| pair | SciRate papers | QIP talks | testable? | why not |")
    A("|---|---|---|---|---|")
    for k, v in report["requested_pairs_status"].items():
        A(f"| {k} | {v['scirate_n_papers']} | {v['qip_n_talks']} | "
          f"{'YES' if v['testable'] else 'NO'} | {v.get('reason_not_testable','')} |")
    A("")
    A("So: **0 of 3 requested pairs are testable.** The predictor side is empty exactly where the "
      "outcome side exists, and vice versa.\n")

    A("## 3. The matcher itself is a problem (calibration)\n")
    cal = report["matcher_calibration"]
    nb, cb = cal["naive_brief_rule"], cal["calibrated_rule"]
    A(f"Before quoting any hit rate, the fuzzy matcher was calibrated against "
      f"{cal['n_synthetic_positives']} synthetic positives (real QIP titles perturbed the way arXiv "
      f"titles genuinely differ from program titles: dropped subtitle, dropped article, case change, "
      f"a dropped word, a truncated tail) and {cal['n_real_negatives']} real negatives (SciRate papers "
      f"matched against QIP lists at impossible lags, where every hit is by construction spurious).\n")
    A("| rule | recall | false-positive rate per paper |")
    A("|---|---|---|")
    A(f"| `{nb['rule']}` (as specified in the brief) | {nb['recall']:.0%} | **{nb['false_positive_rate_per_paper']:.1%}** |")
    A(f"| `{cb['rule']}` (used here) | {cb['recall']:.0%} | {cb['false_positive_rate_per_paper']:.1%} |")
    A("")
    A(f"**The brief's rule as written is unusable.** A {nb['false_positive_rate_per_paper']:.0%} "
      "false-positive rate is the same order as the ~10% base rate the test is trying to beat, so "
      "the naive rule would have manufactured an apparent 'enrichment' out of pure noise. The cause "
      "is structural: `token_set_ratio` compares the shared-token string against shared+leftover "
      "tokens, so any short title whose words are a subset of a longer one scores ~1.0. Real "
      "examples it admitted:\n")
    A("| SciRate paper | 'matched' QIP talk | token-set | jaccard |")
    A("|---|---|---|---|")
    for e in cal["spurious_matches_admitted_by_naive_rule"][:10]:
        A(f"| {trunc(e['scirate_title'], 95)} | {trunc(e['spurious_talk_title'], 70)} | "
          f"{e['token_set_ratio']:.3f} | {e['jaccard']:.3f} |")
    A("")
    A("(Titles are truncated for the table; the first row's SciRate paper is *A Factorization "
      "Identity for Twisted Multinomial Coefficients with Application to Pilot States in "
      "Hamiltonian Decoded Quantum Interferometry* -- the QIP talk title is a literal token subset "
      "of it, which is exactly how the metric gets fooled.)\n")
    A("Adding a symmetric token-set Jaccard guard (>= 0.50) removes essentially all of these at a "
      "cost of ~2% recall. Full threshold grid is in `hindcast.json` under `matcher_calibration."
      "threshold_grid`. All hit rates below use the calibrated rule; the naive count is reported "
      "alongside in the JSON so the difference stays visible.\n")
    survivors = [e for e in cal["spurious_matches_admitted_by_naive_rule"]
                 if e["survives_calibrated_rule"]]
    if survivors:
        A(f"**The guard is not perfect.** {len(survivors)} spurious match(es) survive it, and they "
          "are instructive -- they are near-misses between genuinely adjacent papers rather than "
          "random noise:\n")
        for e in survivors:
            A(f"- `{trunc(e['scirate_title'], 90)}` vs QIP talk `{trunc(e['spurious_talk_title'], 90)}` "
              f"(token-set {e['token_set_ratio']:.3f}, jaccard {e['jaccard']:.3f}) -- different "
              "papers on a shared topic.")
        A("\nSo even the calibrated rule has a residual ~1%/paper false-positive rate. At K=25 that "
          "is ~0.2 expected fake hits; a measured 3-4 hits would still be real signal, but a "
          "measured 1 hit would not be distinguishable from noise.\n")
    A(f"Note: {cal['no_natural_positive_control']} Recall is therefore a synthetic estimate and is "
      "probably optimistic -- real arXiv-vs-program title divergence includes retitling between "
      "preprint and submission, which no perturbation model captures.\n")

    A("## 4. What was computable: off-lag controls\n")
    A("These are *not* tests of the hypothesis. They are placebo/negative controls that at least "
      "validate the matching machinery and bound what a null result looks like.\n")
    A("| pair | lag | SciRate N | QIP talks | matches (calibrated) | matches (naive rule) | top-10 | top-25 | top-50 |")
    A("|---|---|---|---|---|---|---|---|---|")
    for k, b in report["controls"].items():
        hr = b["hit_rates"]
        def g(kk):
            v = hr.get(kk, {}).get("hit_rate")
            return "-" if v is None else f"{v:.1%}"
        A(f"| {k} | {b['lag_years']:+d} | {b['n_scirate_papers']} | {b['n_qip_talks']} | "
          f"{b['n_matches_at_threshold']} | {b['n_matches_naive_brief_rule']} | "
          f"{g('top10')} | {g('top25')} | {g('top50')} |")
    A("")
    A("All of these lags are impossible, so the true hit rate is 0 in every row. The "
      "`matches (naive rule)` column is what the brief's threshold would have reported: a steady "
      "trickle of 5-8 spurious 'hits' per pair, i.e. a fake 12-20% hit rate and a fake ~1.5x "
      "'enrichment' over the submission-pool base rate, from data where no signal can exist. "
      "This is the single most useful number produced by this exercise: **it sets the noise floor "
      "any real result must clear.**\n")
    for k, b in report["controls"].items():
        A(f"### {k} (lag {b['lag_years']:+d})\n")
        if b["matched_pairs"]:
            A(f"Matches under the calibrated rule (`{report['method']['headline_rule']}`):\n")
            A("| SciRate rank | SciRate title | QIP talk title | method | token-set | jaccard |")
            A("|---|---|---|---|---|---|")
            for m in b["matched_pairs"]:
                A(f"| {m['rank']} | {trunc(m['scirate_title'], 90)} | {trunc(m['best_talk_title'], 70)} | "
                  f"{m['match_method']} | {m['token_set_ratio']:.3f} | {m['jaccard']:.3f} |")
        else:
            A(f"No matches under the calibrated rule "
              f"(`{report['method']['headline_rule']}`).\n")
        A("")
        band = b["near_threshold_audit_list"]
        if band:
            A(f"Near-threshold candidates (token-set ratio in {report['method']['audit_band']}), "
              "listed for manual eyeballing -- these are the ones a threshold change would flip. "
              "`naive` = admitted by the brief's bare 0.75 rule; `hit` = survives the Jaccard guard:\n")
            A("| SciRate rank | SciRate title | best QIP talk title | token-set | jaccard | naive | hit |")
            A("|---|---|---|---|---|---|---|")
            for m in band[:25]:
                A(f"| {m['rank']} | {trunc(m['scirate_title'], 80)} | {trunc(m['best_talk_title'], 65)} | "
                  f"{m['token_set_ratio']:.3f} | {m['jaccard']:.3f} | "
                  f"{'Y' if m['is_hit_naive_brief_rule'] else '-'} | {'Y' if m['is_hit'] else '-'} |")
            A("")

    A("## 5. Base rates and enrichment (definitions, unused for lack of a test)\n")
    br = report["base_rate_assumptions"]
    A(f"- **Submission-pool base rate = {br['submission_pool']['value']:.0%}.** {br['submission_pool']['assumption']} "
      "This is the right denominator if you are asking \"given a paper that was submitted to QIP, "
      "does being top-scited predict acceptance?\"")
    A(f"- **All-quant-ph base rate = {br['all_quantph']['value']:.1%}.** {br['all_quantph']['assumption']} "
      "This is the right denominator if you are asking \"given an arbitrary quant-ph paper, does "
      "being top-scited predict it shows up at QIP?\" -- which is the question the predictor is "
      "actually for, and which makes enrichment factors look ~12x larger.")
    A("\nEnrichment = hit_rate / base_rate. Both are reported in `hindcast.json` for every K, so "
      "whichever denominator you accept, the numbers are there once real pairs exist.\n")

    A("## 6. Timing check\n")
    A("QIP N+1 submission deadlines fall in late September/October of year N, so the eligible "
      "arXiv window is roughly Feb(N)..Sep(N) (papers older than ~Feb(N) are usually stale for "
      "QIP; papers after ~Sep(N) miss the deadline). Month histograms of the SciRate lists:\n")
    for y, t in report["timing"].items():
        w = t["qip_submission_window_check"]
        extra = ("  <- artifact: this list is two Wayback snapshots (2026-02, 2026-04), not a "
                 "ranking over the period, so the 100% is vacuous" if y == "2026" else "")
        A(f"**SciRate {y}**: {w['n_in_Feb_Sep_of_year_N']}/{w['n_with_arxiv_date']} papers "
          f"({(w['frac_in_window'] or 0):.0%}) fall in the nominal window {w['window']}.{extra}")
        A(f"  - month histogram: `{t['arxiv_month_histogram']}`")
    A("")
    A("**Consequence, and it is not a small one:** a calendar-year SciRate list is *not* the same "
      "population as the QIP N+1 eligible pool. Papers posted Oct-Dec of year N are top-scited in "
      "year N but arrive too late for QIP N+1 and compete for QIP N+2 instead; papers posted "
      "Jan-Mar of year N may already have been submitted to QIP N. Any measured hit rate for "
      "\"top-K SciRate year N -> QIP N+1\" is therefore mechanically capped well below 100%, "
      "roughly by the in-window fraction above. A sharper version of this predictor would rank on "
      "a Feb..Sep window rather than a calendar year.\n")

    A("## 7. Honest limitations\n")
    A("- **No lag+1 pair has data.** Everything above is inventory and controls; no hit rate, "
      "enrichment factor, or rank gradient for the actual hypothesis can be quoted.")
    A("- **QIP 2026 has zero arXiv ids** (0/158). All matching against it is fuzzy title matching, "
      "which is the weaker channel and is what the audit band exists to police.")
    A("- **QIP 2022 has 24/122 arXiv ids**, and its own notes say the nulls mean \"not verified\", "
      "not \"no preprint exists\" -- an arXiv-API rate limit truncated the back-fill.")
    A(f"- **Merged talks**: QIP 2026 lists 158 papers but fewer talk *slots* "
      f"({report['data_inventory']['qip']['2026']['n_merged']} paper entries sit in shared, merged "
      f"slots); QIP 2022 likewise ({report['data_inventory']['qip']['2022']['n_merged']}). A paper "
      "inside a merged slot still counts as accepted here, which is the right call for this "
      "question, but it means \"talks\" != \"slots\", and any denominator built from slot counts "
      "would be wrong.")
    A("- **`top_2026ytd.json` is two snapshots, not a ranking over the period.** Its 100% "
      "\"in-window\" timing score in section 6 is therefore vacuous -- the window check cannot fail "
      "when every paper comes from two months that both happen to sit inside Feb..Sep.")
    A("- **SciRate 2023 is a 41-paper partial** from a snapshot two months past year-end, on a "
      "trailing-365d window starting ~Mar-2023. K=50 and K=100 are unreachable; K=25 is the "
      "deepest honest cut, and even top-41 is a biased sample of the true top-100.")
    A("- **Scites are not a fixed quantity in time.** SciRate scite counts keep growing after a "
      "paper is posted, and after QIP decisions are made. A snapshot taken in Feb-2024 partly "
      "reflects post-hoc popularity, including popularity *caused by* QIP acceptance. A true "
      "hindcast needs the ranking as it stood at the QIP submission deadline, which no available "
      "source provides.")
    A("- **Selection on the outcome side**: the SciRate 'top' list is not the QIP submission pool. "
      "Many top-scited quant-ph papers (hardware demos, reviews, tutorials) are not QIP-type "
      "theory papers and were likely never submitted; conversely many QIP talks are low-scite "
      "technical results. A hit rate below the submission-pool base rate would not necessarily "
      "refute the predictor -- it could just mean the two populations barely overlap.")
    A("- **Fuzzy matching is asymmetric in error**: token-set ratio over-scores when one title is "
      "a subset of the other (e.g. generic titles like \"Quantum Optimization\"), so false "
      "positives concentrate on short titles. Every borderline case is dumped in section 3 for "
      "manual review rather than silently accepted.\n")

    A("## 8. What would make this testable\n")
    for x in report["verdict"].get("what_would_make_it_testable", []):
        A(f"- {x}")
    A("")

    with open(os.path.join(OUT_DIR, "hindcast.md"), "w") as f:
        f.write("\n".join(L))


if __name__ == "__main__":
    main()
