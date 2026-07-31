#!/usr/bin/env python3
"""
hindcast_v2.py -- REAL hindcast (v2) of the predictor:

    "Papers that are top-ranked by community attention (SciRate scites) or by
     citations (OpenAlex) in year N are strongly enriched among QIP year N+1
     accepted talks."

v1 (hindcast.py) declared this NOT TESTABLE because (a) it looked for QIP talk
lists that had not yet been collected and (b) SciRate 2024/2025 could not be
collected (robots.txt Disallow for ClaudeBot -- still true, still not attempted).

v2 changes:
  * QIP talk lists 2021..2026 are all present; 2025/2026 have back-filled arXiv
    ids (see data/qip_talks/backfill_report.md).
  * An OpenAlex citation proxy (top-100 arXiv-verified quant-ph papers per year,
    2023/2024/2025) stands in for the un-collectable SciRate years.
  * Four lag+1 pairs are now testable:
      SciRate2023 -> QIP2024, OpenAlex2023 -> QIP2024,
      OpenAlex2024 -> QIP2025, OpenAlex2025 -> QIP2026.

The v1 matcher calibration (token_set_ratio >= 0.75 AND token-set Jaccard >= 0.50)
is REUSED verbatim and re-measured on the now-larger negative corpus. One addition:
an "id-conflict veto" -- if a predictor paper and its best fuzzy talk BOTH carry
arXiv ids and those ids differ, the fuzzy match is rejected (they are provably
different papers). This is only available where the QIP side has ids.

Outputs: analysis/hindcast.json, analysis/hindcast.md
"""

import json
import os
import re
import random
import difflib
import datetime
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCIRATE_DIR = os.path.join(ROOT, "data", "scirate")
OPENALEX_DIR = os.path.join(ROOT, "data", "openalex")
QIP_DIR = os.path.join(ROOT, "data", "qip_talks")
OUT_DIR = os.path.join(ROOT, "analysis")

FUZZY_THRESHOLD = 0.75      # v1, from the brief
JACCARD_GUARD = 0.50        # v1, added after calibration
AUDIT_BAND = (0.60, 0.92)

BASE_RATE_SUBMISSION_POOL = 0.10
BASE_RATE_ALL_QUANTPH = 0.008

# v1 calibration numbers, preserved verbatim for the record.
V1_CALIBRATION = {
    "naive_brief_rule": {"rule": "token_set_ratio >= 0.75",
                         "recall": 1.00, "false_positive_rate_per_paper": 0.117},
    "calibrated_rule": {"rule": "token_set_ratio >= 0.75 AND jaccard >= 0.5",
                        "recall": 0.98, "false_positive_rate_per_paper": 0.009},
    "corpus": "280 synthetic positives, 214 real negatives (QIP 2022 + 2026 only)",
}

STOPWORDS = {"a", "an", "the", "of", "for", "and", "with", "in", "on", "to",
             "from", "via", "by", "is", "are", "its"}

_NORM_CACHE = {}
_TOK_CACHE = {}


# --------------------------------------------------------------------------
def normalize_title(t):
    if not t:
        return ""
    hit = _NORM_CACHE.get(t)
    if hit is not None:
        return hit
    s = t.lower()
    s = re.sub(r"\$[^$]*\$", " ", s)
    s = re.sub(r"\\[a-z]+\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\[a-z]+", " ", s)
    s = s.replace("-", " ").replace("_", " ")
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    _NORM_CACHE[t] = s
    return s


def _tokdata(t):
    """(normalized string, token list, token set, sorted-token string) -- cached."""
    hit = _TOK_CACHE.get(t)
    if hit is not None:
        return hit
    n = normalize_title(t)
    toks = [w for w in n.split() if w not in STOPWORDS]
    d = (n, toks, set(toks), " ".join(sorted(toks)))
    _TOK_CACHE[t] = d
    return d


def tokens(t):
    return _tokdata(t)[1]


def _ratio(a, b):
    return difflib.SequenceMatcher(None, a, b).ratio()


def token_set_ratio(t1, t2):
    return score_all(t1, t2)["token_set_ratio"]


def token_sort_ratio(t1, t2):
    return score_all(t1, t2)["token_sort_ratio"]


def jaccard(t1, t2):
    return score_all(t1, t2)["jaccard"]


def score_all(t1, t2):
    n1, _, s1, srt1 = _tokdata(t1)
    n2, _, s2, srt2 = _tokdata(t2)
    if not s1 or not s2:
        tsr = 0.0
    else:
        inter, rest1, rest2 = sorted(s1 & s2), sorted(s1 - s2), sorted(s2 - s1)
        a = " ".join(inter)
        b = " ".join(inter + rest1)
        c = " ".join(inter + rest2)
        tsr = max(_ratio(a, b), _ratio(a, c), _ratio(b, c))
    jac = (len(s1 & s2) / len(s1 | s2)) if (s1 | s2) else 0.0
    return {"token_set_ratio": tsr,
            "token_sort_ratio": _ratio(srt1, srt2),
            "jaccard": jac,
            "plain_ratio": _ratio(n1, n2)}


def is_hit_naive(sc):
    return sc["token_set_ratio"] >= FUZZY_THRESHOLD


def is_hit_calibrated(sc):
    return sc["token_set_ratio"] >= FUZZY_THRESHOLD and sc["jaccard"] >= JACCARD_GUARD


def clean_arxiv(aid):
    if not aid:
        return None
    a = str(aid).strip().lower().replace("arxiv:", "")
    a = re.sub(r"v\d+$", "", a)
    m = re.search(r"(\d{4}\.\d{4,5})", a)
    return m.group(1) if m else None


def arxiv_yymm(aid):
    a = clean_arxiv(aid)
    if not a:
        return None
    return 2000 + int(a[:2]), int(a[2:4])


# --------------------------------------------------------------------------
def load_predictor_lists():
    """SciRate scite lists + OpenAlex citation lists, unified shape."""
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
            p["_score"] = p.get("scites")
        out[("scirate", year)] = {
            "source": "scirate", "year": year, "file": f"data/scirate/{fn}",
            "period": d.get("period"), "n_papers": len(papers), "papers": papers,
            "score_field": "scites", "ytd": bool(m.group(2)),
            "honest_depth": 25 if year == 2023 else None,
        }
    for fn in sorted(os.listdir(OPENALEX_DIR)):
        m = re.match(r"top_cited_(\d{4})\.json$", fn)
        if not m:
            continue
        year = int(m.group(1))
        d = json.load(open(os.path.join(OPENALEX_DIR, fn)))
        papers = d.get("papers") or []
        for i, p in enumerate(papers):
            p["_rank"] = p.get("rank", i + 1)
            p["_arxiv"] = clean_arxiv(p.get("arxiv_id"))
            p["_score"] = p.get("cited_by_count")
        out[("openalex", year)] = {
            "source": "openalex", "year": year, "file": f"data/openalex/{fn}",
            "period": f"arXiv-id year {year}", "n_papers": len(papers),
            "papers": papers, "score_field": "cited_by_count", "ytd": False,
            "honest_depth": 100,
            "fetched_at_utc": d.get("fetched_at_utc"),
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
        n_ids = sum(1 for t in talks if t["_arxiv"])
        out[year] = {
            "file": f"data/qip_talks/{fn}", "n_talks": len(talks),
            "n_talks_with_arxiv": n_ids,
            "id_coverage": round(n_ids / len(talks), 4) if talks else 0.0,
            "n_merged": sum(1 for t in talks
                            if "merged" in (str(t.get("type")) or "").lower()
                            or t.get("merged_with_others") is True),
            "talks": talks,
        }
    return out


# --------------------------------------------------------------------------
def match_pair(pred_entry, qip_entry):
    papers = pred_entry["papers"]
    talks = qip_entry["talks"]
    talk_by_arxiv = {t["_arxiv"]: t for t in talks if t["_arxiv"]}

    results = []
    for p in papers:
        pid = p["_arxiv"]
        if pid and pid in talk_by_arxiv:
            best = talk_by_arxiv[pid]
            sc = {"token_set_ratio": 1.0, "token_sort_ratio": 1.0,
                  "jaccard": 1.0, "plain_ratio": 1.0}
            method, conflict = "arxiv_id", False
        else:
            best, sc = None, None
            for t in talks:
                s = score_all(p.get("title", ""), t.get("title", ""))
                if sc is None or s["token_set_ratio"] > sc["token_set_ratio"]:
                    sc, best = s, t
            method = "fuzzy_title"
            bid = best["_arxiv"] if best else None
            conflict = bool(pid and bid and pid != bid)

        hit_cal = is_hit_calibrated(sc)
        results.append({
            "rank": p["_rank"],
            "pred_title": p.get("title"),
            "pred_arxiv": p.get("arxiv_id"),
            "score": p.get("_score"),
            "best_talk_title": best.get("title") if best else None,
            "best_talk_type": best.get("type") if best else None,
            "best_talk_arxiv": best.get("arxiv_id") if best else None,
            "match_method": method,
            "id_conflict": conflict,
            "token_set_ratio": round(sc["token_set_ratio"], 4),
            "token_sort_ratio": round(sc["token_sort_ratio"], 4),
            "jaccard": round(sc["jaccard"], 4),
            "plain_ratio": round(sc["plain_ratio"], 4),
            # headline rule: exact id, or guarded fuzzy that is not id-contradicted
            "is_hit": bool(hit_cal and not conflict),
            "is_hit_no_veto": bool(hit_cal),
            "is_hit_naive_brief_rule": bool(is_hit_naive(sc)),
        })
    return results


# --------------------------------------------------------------------------
def calibrate(qip, preds, seed=0):
    """v1 calibration, re-run on the now-larger corpus.

    POSITIVES (synthetic): QIP talk titles perturbed the way arXiv titles differ
    from program titles.
    NEGATIVES (real): predictor papers x QIP talk lists at impossible lags.
    """
    rng = random.Random(seed)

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
        for t in [t.get("title", "") for t in q["talks"] if t.get("title")]:
            pos.append(score_all(perturb(t), t))

    neg, neg_examples = [], []
    for (src, sy), s in preds.items():
        if s["n_papers"] == 0:
            continue
        for qy, q in qip.items():
            if q["n_talks"] == 0 or (qy - sy) == 1:
                continue      # never let a real lag+1 pair into the negative set
            if qy > sy:
                continue      # forward lags >= 2 could still contain real matches
            for p in s["papers"]:
                best, sc = None, None
                for t in q["talks"]:
                    x = score_all(p.get("title", ""), t.get("title", ""))
                    if sc is None or x["token_set_ratio"] > sc["token_set_ratio"]:
                        sc, best = x, t
                neg.append(sc)
                if is_hit_naive(sc):
                    neg_examples.append({
                        "predictor": f"{src}{sy}", "qip_year": qy,
                        "pred_title": p.get("title"),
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
        "v1_calibration_preserved": V1_CALIBRATION,
        "n_synthetic_positives": len(pos),
        "n_real_negatives": len(neg),
        "negative_construction": ("predictor lists x QIP talk lists at BACKWARD/zero lags only "
                                  "(QIP year <= predictor year), which cannot contain a true match; "
                                  "all lag+1 pairs excluded by construction"),
        "naive_brief_rule": {
            "rule": f"token_set_ratio >= {FUZZY_THRESHOLD}",
            "recall": rate(pos, is_hit_naive),
            "false_positive_rate_per_paper": rate(neg, is_hit_naive)},
        "calibrated_rule": {
            "rule": f"token_set_ratio >= {FUZZY_THRESHOLD} AND jaccard >= {JACCARD_GUARD}",
            "recall": rate(pos, is_hit_calibrated),
            "false_positive_rate_per_paper": rate(neg, is_hit_calibrated)},
        "threshold_grid": grid,
        "spurious_matches_admitted_by_naive_rule":
            sorted(neg_examples, key=lambda x: -x["token_set_ratio"])[:40],
        "n_spurious_admitted_by_naive_rule": len(neg_examples),
        "n_spurious_surviving_guard": sum(1 for e in neg_examples if e["survives_calibrated_rule"]),
    }


# --------------------------------------------------------------------------
def hit_rate_stats(results, fp_rate, ks=(10, 25, 50, 100)):
    by_rank = sorted(results, key=lambda r: r["rank"])
    out = {}
    for k in ks:
        sub = [r for r in by_rank if r["rank"] <= k]
        if not sub:
            out[f"top{k}"] = {"n_papers_available": 0, "hits": None, "hit_rate": None,
                              "note": "depth unavailable"}
            continue
        hits = [r for r in sub if r["is_hit"]]
        n_exact = sum(1 for r in hits if r["match_method"] == "arxiv_id")
        n_fuzzy_channel = sum(1 for r in sub if r["match_method"] == "fuzzy_title")
        hr = len(hits) / len(sub)
        naive = sum(1 for r in sub if r["is_hit_naive_brief_rule"])
        out[f"top{k}"] = {
            "requested_K": k, "n_papers_available": len(sub), "truncated": len(sub) < k,
            "hits": len(hits), "hits_exact_id": n_exact,
            "hits_fuzzy": len(hits) - n_exact,
            "hits_naive_brief_rule": naive,
            "hit_rate": round(hr, 4),
            "hit_rate_naive_brief_rule": round(naive / len(sub), 4),
            "enrichment_vs_submission_pool": round(hr / BASE_RATE_SUBMISSION_POOL, 3),
            "enrichment_vs_all_quantph": round(hr / BASE_RATE_ALL_QUANTPH, 3),
            # expected fakes: only the fuzzy channel can manufacture a hit
            "expected_spurious_hits": round(fp_rate * n_fuzzy_channel, 2),
            "expected_spurious_hits_naive_rule": round(
                V1_CALIBRATION["naive_brief_rule"]["false_positive_rate_per_paper"]
                * n_fuzzy_channel, 2),
            "hits_minus_expected_spurious": round(len(hits) - fp_rate * n_fuzzy_channel, 2),
        }
    strata = {}
    for lo, hi in [(1, 10), (11, 25), (26, 50), (51, 100)]:
        sub = [r for r in by_rank if lo <= r["rank"] <= hi]
        if not sub:
            strata[f"{lo}-{hi}"] = {"n": 0, "hits": None, "hit_rate": None}
        else:
            h = sum(1 for r in sub if r["is_hit"])
            strata[f"{lo}-{hi}"] = {"n": len(sub), "hits": h,
                                    "hit_rate": round(h / len(sub), 4)}
    out["_rank_strata"] = strata
    out["_n_papers_total"] = len(results)
    return out


def month_histogram(papers):
    c = Counter()
    for p in papers:
        ym = arxiv_yymm(p.get("arxiv_id"))
        if ym:
            c[f"{ym[0]}-{ym[1]:02d}"] += 1
    return dict(sorted(c.items()))


def timing_check(year, papers):
    inwin = tot = 0
    for p in papers:
        ym = arxiv_yymm(p.get("arxiv_id"))
        if not ym:
            continue
        tot += 1
        y, m = ym
        if y == year and 2 <= m <= 9:
            inwin += 1
    return {"n_with_arxiv_date": tot, "n_in_Feb_Sep_of_year_N": inwin,
            "frac_in_window": round(inwin / tot, 4) if tot else None,
            "window": f"{year}-02 .. {year}-09"}


# --------------------------------------------------------------------------
# TREND leave-one-year-out validation (task 2) -- fully offline
# --------------------------------------------------------------------------
def linreg(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    den = sum((x - mx) ** 2 for x in xs)
    slope = 0.0 if den == 0 else sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / den
    return slope, my - slope * mx


def spearman(a, b):
    def rank(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
                j += 1
            avg = (i + j) / 2.0 + 1
            for k in range(i, j + 1):
                r[order[k]] = avg
            i = j + 1
        return r
    ra, rb = rank(a), rank(b)
    n = len(a)
    ma, mb = sum(ra) / n, sum(rb) / n
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    da = sum((x - ma) ** 2 for x in ra) ** 0.5
    db = sum((y - mb) ** 2 for y in rb) ** 0.5
    return num / (da * db) if da and db else 0.0


def pearson(a, b):
    n = len(a)
    ma, mb = sum(a) / n, sum(b) / n
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    da = sum((x - ma) ** 2 for x in a) ** 0.5
    db = sum((y - mb) ** 2 for y in b) ** 0.5
    return num / (da * db) if da and db else 0.0


def trend_loo():
    tt = json.load(open(os.path.join(OUT_DIR, "talk_topics.json")))
    recs = tt["talks"]
    years = [2021, 2022, 2023, 2024, 2025, 2026]
    totals = Counter(r["year"] for r in recs)
    topics = sorted({t for r in recs for t in r["topics"]})
    counts = {t: {y: 0 for y in years} for t in topics}
    for r in recs:
        for t in r["topics"]:
            counts[t][r["year"]] += 1
    shares = {t: {y: 100.0 * counts[t][y] / totals[y] for y in years} for t in topics}

    TRAIN = [2021, 2022, 2023, 2024, 2025]
    rows = []
    for t in topics:
        ys = [shares[t][y] for y in TRAIN]
        slope, inter = linreg(TRAIN, ys)
        pred_trend = max(0.0, slope * 2026 + inter)     # shares cannot be negative
        pred_trend_raw = slope * 2026 + inter
        rows.append({
            "topic": t,
            "shares_pct": {str(y): round(shares[t][y], 3) for y in years},
            "counts": {str(y): counts[t][y] for y in years},
            "train_slope_pp_per_year": round(slope, 4),
            "pred_2026_trend_pct": round(pred_trend, 3),
            "pred_2026_trend_pct_unclipped": round(pred_trend_raw, 3),
            "pred_2026_persistence_pct": round(shares[t][2025], 3),
            "pred_2026_mean2021_2025_pct": round(sum(ys) / len(ys), 3),
            "actual_2026_pct": round(shares[t][2026], 3),
        })

    def metrics(key):
        errs = [abs(r[key] - r["actual_2026_pct"]) for r in rows]
        se = [(r[key] - r["actual_2026_pct"]) ** 2 for r in rows]
        pv = [r[key] for r in rows]
        av = [r["actual_2026_pct"] for r in rows]
        return {"MAE_pp": round(sum(errs) / len(errs), 4),
                "RMSE_pp": round((sum(se) / len(se)) ** 0.5, 4),
                "max_abs_err_pp": round(max(errs), 4),
                "spearman_vs_actual": round(spearman(pv, av), 4),
                "pearson_vs_actual": round(pearson(pv, av), 4),
                "n_topics": len(rows)}

    models = {
        "trend_linear_slope_2021_2025": metrics("pred_2026_trend_pct"),
        "persistence_2025": metrics("pred_2026_persistence_pct"),
        "mean_2021_2025": metrics("pred_2026_mean2021_2025_pct"),
    }
    # per-topic winner tally
    tally = Counter()
    for r in rows:
        cand = {"trend": abs(r["pred_2026_trend_pct"] - r["actual_2026_pct"]),
                "persistence": abs(r["pred_2026_persistence_pct"] - r["actual_2026_pct"]),
                "mean": abs(r["pred_2026_mean2021_2025_pct"] - r["actual_2026_pct"])}
        tally[min(cand, key=cand.get)] += 1

    # also: does the trend model at least get the DIRECTION of change right?
    dir_correct = dir_total = 0
    for r in rows:
        pd_ = r["pred_2026_trend_pct"] - r["pred_2026_persistence_pct"]
        ad = r["actual_2026_pct"] - r["pred_2026_persistence_pct"]
        if abs(ad) < 1e-9:
            continue
        dir_total += 1
        if pd_ * ad > 0:
            dir_correct += 1

    # sanity: rolling one-step-ahead over earlier held-out years too
    rolling = {}
    for held in (2024, 2025, 2026):
        train = [y for y in years if y < held]
        if len(train) < 3:
            continue
        pt, pp, pm, ac = [], [], [], []
        for t in topics:
            ys = [shares[t][y] for y in train]
            s, i0 = linreg(train, ys)
            pt.append(max(0.0, s * held + i0))
            pp.append(shares[t][train[-1]])
            pm.append(sum(ys) / len(ys))
            ac.append(shares[t][held])
        mae = lambda p: round(sum(abs(x - y) for x, y in zip(p, ac)) / len(ac), 4)
        rolling[str(held)] = {
            "train_years": train,
            "trend_MAE_pp": mae(pt), "persistence_MAE_pp": mae(pp), "mean_MAE_pp": mae(pm),
            "trend_spearman": round(spearman(pt, ac), 4),
            "persistence_spearman": round(spearman(pp, ac), 4),
            "mean_spearman": round(spearman(pm, ac), 4),
        }

    best = min(models, key=lambda k: models[k]["MAE_pp"])
    return {
        "design": ("Leave-one-year-out: fit the SAME model used by topic_trends.json "
                   "(OLS linear regression of topic share in pp on calendar year) to "
                   "2021-2025 only, predict 2026, score against the held-out actual "
                   "2026 shares. Baselines: persistence (2025 share) and 2021-2025 mean. "
                   "100% offline -- uses only analysis/talk_topics.json."),
        "n_topics": len(topics),
        "talks_per_year": {str(y): totals[y] for y in years},
        "models": models,
        "best_model_by_MAE": best,
        "per_topic_winner_tally": dict(tally),
        "direction_of_change_accuracy": {
            "n_topics_scored": dir_total,
            "n_correct": dir_correct,
            "accuracy": round(dir_correct / dir_total, 4) if dir_total else None,
            "note": "does trend predict the SIGN of the 2025->2026 move?",
        },
        "rolling_one_step_ahead": rolling,
        "per_topic": sorted(rows, key=lambda r: -r["actual_2026_pct"]),
    }


# --------------------------------------------------------------------------
def main():
    preds = load_predictor_lists()
    qip = load_qip()

    report = {
        "version": 2,
        "generated_at_utc": datetime.datetime.utcnow().isoformat() + "Z",
        "supersedes": ("v1 hindcast.json / hindcast.md, whose verdict NOT_TESTABLE is "
                       "now WITHDRAWN: it was caused by missing QIP talk files "
                       "(2021/2023/2024/2025 absent at the time) plus un-collectable "
                       "SciRate 2024/2025. QIP 2021-2026 are now on disk with back-filled "
                       "arXiv ids, and an OpenAlex citation proxy substitutes for SciRate."),
        "generated_for": "QIP hindcast v2: are top-ranked year-N quant-ph papers enriched among QIP N+1 talks?",
        "method": {
            "fuzzy_threshold": FUZZY_THRESHOLD,
            "jaccard_guard": JACCARD_GUARD,
            "headline_rule": (f"arXiv-id exact match, OR (token_set_ratio >= {FUZZY_THRESHOLD} "
                              f"AND jaccard >= {JACCARD_GUARD} AND no arXiv-id conflict)"),
            "brief_specified_rule": f"token_set_ratio >= {FUZZY_THRESHOLD} (reported alongside; unusable)",
            "id_conflict_veto": ("new in v2: if predictor paper and best fuzzy talk both carry "
                                 "arXiv ids and they differ, the fuzzy match is rejected"),
            "audit_band": list(AUDIT_BAND),
        },
        "base_rate_assumptions": {
            "submission_pool": {"value": BASE_RATE_SUBMISSION_POOL,
                                "assumption": "QIP accepts ~100-165 talks from ~1000+ plausible submissions => ~10%."},
            "all_quantph": {"value": BASE_RATE_ALL_QUANTPH,
                            "assumption": "arXiv quant-ph posts ~17k-20k/yr; QIP accepts ~150 => ~0.8%."},
        },
        "data_inventory": {
            "predictor_lists": {f"{s}_{y}": {k: v for k, v in e.items() if k != "papers"}
                                for (s, y), e in sorted(preds.items())},
            "qip": {str(y): {k: v for k, v in e.items() if k != "talks"}
                    for y, e in sorted(qip.items())},
        },
        "pairs": {}, "controls": {}, "requested_pairs_status": {},
    }

    requested = [("scirate", 2023, 2024), ("openalex", 2023, 2024),
                 ("openalex", 2024, 2025), ("openalex", 2025, 2026)]

    cal = calibrate(qip, preds)
    report["matcher_calibration"] = cal
    fp_rate = cal["calibrated_rule"]["false_positive_rate_per_paper"]

    testable = []
    for src, sy, qy in requested:
        s, q = preds.get((src, sy)), qip.get(qy)
        st = {"predictor_file": s["file"] if s else None,
              "predictor_n_papers": s["n_papers"] if s else 0,
              "qip_file": q["file"] if q else None,
              "qip_n_talks": q["n_talks"] if q else 0,
              "qip_id_coverage": q["id_coverage"] if q else None}
        st["testable"] = bool(s and q and s["n_papers"] and q["n_talks"])
        if st["testable"]:
            testable.append((src, sy, qy))
        report["requested_pairs_status"][f"{src}{sy}->qip{qy}"] = st

    for (src, sy), s in sorted(preds.items()):
        if s["n_papers"] == 0:
            continue
        for qy, q in sorted(qip.items()):
            if q["n_talks"] == 0:
                continue
            lag = qy - sy
            if lag != 1 and not (lag <= 0):
                continue          # keep lag+1 tests and backward-lag placebos only
            res = match_pair(s, q)
            hits = [r for r in res if r["is_hit"]]
            audit = sorted([r for r in res
                            if AUDIT_BAND[0] <= r["token_set_ratio"] <= AUDIT_BAND[1]],
                           key=lambda r: -r["token_set_ratio"])
            key = f"{src}{sy}_x_qip{qy}"
            block = {
                "predictor_source": src, "predictor_year": sy, "qip_year": qy,
                "lag_years": lag, "is_requested_lag_plus1": lag == 1,
                "role": ("PRIMARY hindcast test" if lag == 1
                         else "off-lag placebo (NOT evidence about the hypothesis)"),
                "n_predictor_papers": s["n_papers"], "n_qip_talks": q["n_talks"],
                "n_qip_talks_with_arxiv_id": q["n_talks_with_arxiv"],
                "qip_id_coverage": q["id_coverage"],
                "n_matches": len(hits),
                "n_matches_exact_id": sum(1 for r in hits if r["match_method"] == "arxiv_id"),
                "n_matches_fuzzy": sum(1 for r in hits if r["match_method"] == "fuzzy_title"),
                "n_matches_no_veto": sum(1 for r in res if r["is_hit_no_veto"]),
                "n_matches_naive_brief_rule": sum(1 for r in res if r["is_hit_naive_brief_rule"]),
                "n_id_conflicts_vetoed": sum(1 for r in res
                                             if r["is_hit_no_veto"] and r["id_conflict"]),
                "matched_pairs": [{k: r[k] for k in
                                   ("rank", "pred_title", "pred_arxiv", "score",
                                    "best_talk_title", "best_talk_type", "best_talk_arxiv",
                                    "match_method", "token_set_ratio", "jaccard")}
                                  for r in sorted(hits, key=lambda r: r["rank"])],
                "near_threshold_audit_list": [{k: r[k] for k in
                                               ("rank", "pred_title", "best_talk_title",
                                                "token_set_ratio", "jaccard", "id_conflict",
                                                "is_hit", "is_hit_naive_brief_rule")}
                                              for r in audit[:30]],
                "hit_rates": hit_rate_stats(res, fp_rate),
            }
            if lag == 1:
                report["pairs"][key] = block
            else:
                report["controls"][key] = block

    timing = {}
    for (src, sy), s in sorted(preds.items()):
        if s["n_papers"] == 0:
            continue
        timing[f"{src}_{sy}"] = {
            "arxiv_month_histogram": month_histogram(s["papers"]),
            "qip_submission_window_check": timing_check(sy, s["papers"]),
        }
    report["timing"] = timing

    report["trend_leave_one_year_out"] = trend_loo()
    report["verdict"] = build_verdict(report)

    with open(os.path.join(OUT_DIR, "hindcast.json"), "w") as f:
        json.dump(report, f, indent=2)
    write_md(report)
    print(json.dumps({"testable": [f"{a}{b}->qip{c}" for a, b, c in testable],
                      "pairs": {k: {"hits": v["n_matches"],
                                    "top25": v["hit_rates"]["top25"]["hit_rate"]}
                                for k, v in report["pairs"].items()},
                      "verdict": report["verdict"]["headline"]}, indent=2))


def build_verdict(report):
    P = report["pairs"]
    fp = report["matcher_calibration"]["calibrated_rule"]["false_positive_rate_per_paper"]
    lines = {}
    for k, b in P.items():
        hr = b["hit_rates"]
        lines[k] = {
            "top10": hr["top10"]["hit_rate"], "top25": hr["top25"]["hit_rate"],
            "top50": hr["top50"]["hit_rate"], "top100": hr["top100"]["hit_rate"],
            "hits_top25": hr["top25"]["hits"],
            "expected_spurious_top25": hr["top25"]["expected_spurious_hits"],
            "enrichment_vs_submission_pool_top25": hr["top25"]["enrichment_vs_submission_pool"],
            "enrichment_vs_all_quantph_top25": hr["top25"]["enrichment_vs_all_quantph"],
        }
    loo = report["trend_leave_one_year_out"]
    return {
        "status": "TESTED",
        "supersedes_v1_status": "NOT_TESTABLE (withdrawn)",
        "residual_fp_rate_per_paper": fp,
        "per_pair": lines,
        "headline": "see hindcast.md section 2",
        "trend_best_model": loo["best_model_by_MAE"],
        "trend_models": loo["models"],
    }


VERDICT_MD = """### Verdict

**The predictor is real \u2014 but only when it is instrumented with SciRate scites. The OpenAlex
citation proxy does not reproduce it and must not be substituted for it.**

The cleanest evidence is a head-to-head: two different year-2023 rankings, scored against the
*same* 114 QIP 2024 talks with the *same* matcher.

| year-2023 ranking | top-25 hit rate | hits | expected fakes | enrich vs 10% | enrich vs 0.8% | binomial p vs 10% |
|---|---|---|---|---|---|---|
| **SciRate scites** (`top_2023.json`) | **40.0%** | 10/25 | 0.16 | **4.0x** | **50x** | 7.9e-05 |
| OpenAlex citations (`top_cited_2023.json`) | 4.0% | 1/25 | 0.16 | 0.40x | 5.0x | 1.0 (below base rate) |

Fisher exact between those two columns: **p = 0.0046**. The only thing that changed is which
ranking was used, so the 10x gap is a property of the instrument, not of the matcher, the year,
or the target list.

Three further facts pin it down:

1. **SciRate has a clean monotone rank gradient** \u2014 50.0% (ranks 1\u201310) \u2192 33.3% (11\u201325) \u2192 25.0%
   (26\u201341). Higher on the list really does mean more likely to be a QIP talk. Every one of the 14
   matches is a *verbatim* title match (10 of 14 at token-set 1.000 / Jaccard 1.000), i.e. these
   are the same papers, not near-neighbours. Expected fake hits at K=25 is 0.16 against 10
   measured.
2. **OpenAlex has no gradient and no signal at any depth.** Pooled over 2023\u21922024, 2024\u21922025 and
   2025\u21922026 it is 4 hits / 300 papers = 1.3% at K=100, against ~1.9 expected fakes; p = 0.22 even
   against the *all-quant-ph* 0.8% base rate, and it never clears the 10% submission-pool base
   rate at any K in any year. Its per-year hit counts (3, 1, 0) decline exactly as post-hoc
   citation accumulation would predict, which is the signature of the reverse-causality artefact,
   not of prediction.
3. **The structural reason is population, not method.** The OpenAlex top-10s are Qiskit, quantum
   imaging, satellite QKD, quantum-metrology reviews and "Quantum computing for finance". That is
   the citation elite of *all* of quant-ph; QIP's programme is drawn from a different population.
   SciRate scites are cast by the quant-ph theory community \u2014 the same people who submit to and
   referee for QIP \u2014 which is why the SciRate list overlaps QIP by 34% and the OpenAlex list by 1%.

**Sensitivity (SciRate pair).** Restricting to the nominal Feb\u2013Sep 2023 submission window leaves
9/31 = 29.0% (p = 0.0026 vs the 10% base rate); the 10 out-of-window Oct\u2013Dec 2023 papers score
5/10 = 50%. The out-of-window papers are the ones most exposed to reverse causality (the QIP 2024
programme was public before the 2024-02-29 snapshot was taken), so 29% is the conservative floor
and 40% the headline. **Both clear the 10% base rate; the conclusion does not depend on which you
take.**

"""


DECISION_MD = """**1. The momentum weight in `predictions.md` stays at 0.10. Do not raise it. The ranking does
not change.**

The stated reason for the 0.10 was two-part: (i) the SciRate predictor was unvalidated, and (ii)
`top_2026ytd.json` is not a top-scited year ranking. Part (i) is now **withdrawn** \u2014 the predictor
is validated at 4x enrichment. Part (ii) is **untouched, and it is the binding constraint.** The
instrument that scored 40%@25 is a *trailing-365-day scite ranking* (`top_2023.json`). The file
that actually feeds component (b) is two Wayback snapshots of the *recent* quant-ph listing
(2026-02-06, 2026-04-02), whose median scite count is ~2 and 27 of whose 66 papers have \u22642 scites.
This hindcast supplies the strongest possible argument that you cannot transfer a validation
across instruments: swapping the ranking instrument while holding everything else fixed moved the
hit rate from 40% to 4% (\u00a70, Fisher p = 0.0046). Raising (b) on the strength of a result measured
on a different file would be exactly the error this exercise just quantified.

**2. Do not patch the SciRate gap with OpenAlex.** The obvious repair \u2014 "use `top_cited_2025.json`
as the momentum column since SciRate 2025 is empty" \u2014 is now measured and refuted: 0/100 hits
against QIP 2026, 1/100 against QIP 2025, pooled 1.3% at K=100 versus a 0.8% null. OpenAlex
citation rank carries no information about QIP acceptance. Keep the OpenAlex files for what they
are good for (a sanity check on which topics are visible outside the QIP bubble) and keep them out
of the momentum column.

**3. What *would* justify raising (b) to 0.25\u20130.30:** one artefact \u2014 a trailing-365-day SciRate
quant-ph top list for 2026, obtained by a route that respects scirate.com's robots.txt (the site
owner, an API key, or a permitted archive). That is a single, well-defined data acquisition, and
it is now the highest-value unblocked item in the campaign: it converts a 0.10 qualitative column
into a 0.30 measured one.

**4. Separate flag, on component (a) rather than (b): the trend model failed its own validation.**
Leave-one-year-out (\u00a76) shows that extrapolating the OLS share-slope is *not* better than doing
nothing: MAE 2.28pp versus 1.97pp for a flat 2021\u20132025 mean, and rank correlation 0.60 versus 0.68
for plain persistence. It loses to the mean baseline in all three rolling held-out years, and its
direction-of-change accuracy is 17/30 = 57%, i.e. a coin flip. Concretely it predicted
`entanglement_theory` at 10.5% (actual 3.8%) and `nonlocality_selftesting` at 1.7% (actual 7.6%).
Component (a) should therefore be scored on the **level** (recent 2-year share) and not on the
slope. The ranking rows most exposed to this are the slope-driven promotions \u2014 #4 fault tolerance
(slope +1.39) above all \u2014 which should not be read as more secure than the level-driven #1 and #2.
"""


def trunc(s, n):
    s = (s or "").replace("|", "\\|")
    return s if len(s) <= n else s[:n - 1] + "\u2026"


def pct(v):
    return "-" if v is None else f"{v:.1%}"


def write_md(rep):
    L = []
    A = L.append
    cal = rep["matcher_calibration"]
    fp = cal["calibrated_rule"]["false_positive_rate_per_paper"]
    P = rep["pairs"]

    A("# Hindcast v2: are top-ranked year-N quant-ph papers enriched among QIP N+1 talks?\n")
    A(f"*Generated {rep['generated_at_utc']}. **This file supersedes v1.** The v1 verdict "
      "(`NOT_TESTABLE`) is withdrawn — it was a data-availability artefact, not a finding. "
      "The v1 matcher calibration is kept (§4) because it is still the thing that makes the "
      "numbers below readable.*\n")

    A("## 0. Bottom line\n")
    tot_hits = sum(b["n_matches"] for b in P.values())
    A(f"Four lag+1 pairs are now testable. Across all four, **{tot_hits} predictor papers out of "
      f"{sum(b['n_predictor_papers'] for b in P.values())} matched a QIP N+1 talk.**\n")
    A("| pair | K=10 | K=25 | K=50 | K=100 | hits@25 | expected fakes@25 | enrich@25 vs 10% | enrich@25 vs 0.8% |")
    A("|---|---|---|---|---|---|---|---|---|")
    for k, b in P.items():
        hr = b["hit_rates"]
        A(f"| `{k}` | {pct(hr['top10']['hit_rate'])} | {pct(hr['top25']['hit_rate'])} | "
          f"{pct(hr['top50']['hit_rate'])} | {pct(hr['top100']['hit_rate'])} | "
          f"{hr['top25']['hits']} | {hr['top25']['expected_spurious_hits']} | "
          f"{hr['top25']['enrichment_vs_submission_pool']:.2f}x | "
          f"{hr['top25']['enrichment_vs_all_quantph']:.1f}x |")
    A("")
    A(VERDICT_MD)

    A("## 1. What changed since v1\n")
    A(rep["supersedes"] + "\n")
    A("| predictor list | file | papers | usable depth |")
    A("|---|---|---|---|")
    for k, e in rep["data_inventory"]["predictor_lists"].items():
        A(f"| `{k}` | `{e['file']}` | {e['n_papers']} | "
          f"{e['honest_depth'] if e['honest_depth'] else 'n/a'} |")
    A("")
    A("| QIP year | file | talks | with arXiv id | id coverage |")
    A("|---|---|---|---|---|")
    for y, e in rep["data_inventory"]["qip"].items():
        A(f"| {y} | `{e['file']}` | {e['n_talks']} | {e['n_talks_with_arxiv']} | "
          f"{e['id_coverage']:.0%} |")
    A("")
    A("**SciRate 2024/2025 were still not collected** — scirate.com's robots.txt disallows "
      "`ClaudeBot` and no attempt was made to evade it. The OpenAlex citation lists are the "
      "substitute, and they are a *different* signal (accumulated citations, not same-week "
      "community attention). Read §6 before treating them as interchangeable.\n")

    A("## 2. The primary lag+1 results\n")
    for k, b in P.items():
        hr = b["hit_rates"]
        A(f"### `{k}` — {b['n_predictor_papers']} papers vs {b['n_qip_talks']} QIP {b['qip_year']} "
          f"talks ({b['qip_id_coverage']:.0%} of talks carry an arXiv id)\n")
        A("| K | papers | hits | of which exact-id | of which fuzzy | hit rate | expected fake hits | hits − fakes | enrich vs 10% | enrich vs 0.8% | naive-rule hits |")
        A("|---|---|---|---|---|---|---|---|---|---|---|")
        for kk in ("top10", "top25", "top50", "top100"):
            e = hr[kk]
            if e.get("hits") is None:
                A(f"| {kk[3:]} | 0 | — | — | — | — | — | — | — | — | — |")
                continue
            A(f"| {kk[3:]}{' (truncated to %d)' % e['n_papers_available'] if e['truncated'] else ''} "
              f"| {e['n_papers_available']} | **{e['hits']}** | {e['hits_exact_id']} | "
              f"{e['hits_fuzzy']} | **{e['hit_rate']:.1%}** | {e['expected_spurious_hits']} | "
              f"{e['hits_minus_expected_spurious']} | "
              f"{e['enrichment_vs_submission_pool']:.2f}x | {e['enrichment_vs_all_quantph']:.1f}x | "
              f"{e['hits_naive_brief_rule']} |")
        A("")
        st = hr["_rank_strata"]
        A("Rank gradient (does being *higher* on the list help?):\n")
        A("| rank band | n | hits | hit rate |")
        A("|---|---|---|---|")
        for band in ("1-10", "11-25", "26-50", "51-100"):
            s = st[band]
            A(f"| {band} | {s['n']} | {'—' if s['hits'] is None else s['hits']} | {pct(s['hit_rate'])} |")
        A("")
        if b["n_id_conflicts_vetoed"]:
            A(f"*{b['n_id_conflicts_vetoed']} guarded-fuzzy match(es) were vetoed because the "
              "predictor paper and the matched talk carry different arXiv ids.*\n")
        if b["matched_pairs"]:
            A("Matches:\n")
            A("| rank | score | predictor paper | QIP talk | method | token-set | jaccard |")
            A("|---|---|---|---|---|---|---|")
            for m in b["matched_pairs"]:
                A(f"| {m['rank']} | {m['score']} | {trunc(m['pred_title'], 78)} | "
                  f"{trunc(m['best_talk_title'], 70)} | {m['match_method']} | "
                  f"{m['token_set_ratio']:.3f} | {m['jaccard']:.3f} |")
            A("")
        else:
            A("**No matches at all.**\n")
        band = [x for x in b["near_threshold_audit_list"]][:12]
        if band:
            A("Near-threshold audit band (token-set 0.60–0.92) — the calls a threshold change would flip:\n")
            A("| rank | predictor paper | best QIP talk | token-set | jaccard | naive | hit |")
            A("|---|---|---|---|---|---|---|")
            for m in band:
                A(f"| {m['rank']} | {trunc(m['pred_title'], 70)} | {trunc(m['best_talk_title'], 60)} | "
                  f"{m['token_set_ratio']:.3f} | {m['jaccard']:.3f} | "
                  f"{'Y' if m['is_hit_naive_brief_rule'] else '-'} | {'Y' if m['is_hit'] else '-'} |")
            A("")

    A("## 3. Off-lag placebo controls\n")
    A("Backward/zero lags only (QIP year ≤ predictor year), where a true match is impossible. "
      "These bound what a null looks like.\n")
    A("| pair | lag | predictor n | QIP talks | hits (headline rule) | hits (naive rule) |")
    A("|---|---|---|---|---|---|")
    for k, b in rep["controls"].items():
        A(f"| `{k}` | {b['lag_years']:+d} | {b['n_predictor_papers']} | {b['n_qip_talks']} | "
          f"{b['n_matches']} | {b['n_matches_naive_brief_rule']} |")
    A("")

    A("## 4. Matcher calibration (v1, preserved and re-measured)\n")
    v1 = cal["v1_calibration_preserved"]
    A("v1's calibration is the reason any of the numbers above are readable, so it is kept verbatim:\n")
    A("| rule | recall (synthetic +ves) | FP rate / paper (v1 corpus) | FP rate / paper (v2 corpus) |")
    A("|---|---|---|---|")
    A(f"| `{v1['naive_brief_rule']['rule']}` — the brief's rule | "
      f"{v1['naive_brief_rule']['recall']:.0%} | **{v1['naive_brief_rule']['false_positive_rate_per_paper']:.1%}** | "
      f"**{cal['naive_brief_rule']['false_positive_rate_per_paper']:.1%}** |")
    A(f"| `{v1['calibrated_rule']['rule']}` — used here | "
      f"{v1['calibrated_rule']['recall']:.0%} | {v1['calibrated_rule']['false_positive_rate_per_paper']:.1%} | "
      f"{cal['calibrated_rule']['false_positive_rate_per_paper']:.1%} |")
    A("")
    A(f"v2 corpus: {cal['n_synthetic_positives']} synthetic positives, {cal['n_real_negatives']} "
      f"real negatives ({cal['negative_construction']}). The v1 conclusion is unchanged and if "
      "anything reinforced: the bare `token_set_ratio >= 0.75` rule from the brief manufactures "
      f"hits at ~{cal['naive_brief_rule']['false_positive_rate_per_paper']:.0%}/paper, which is the "
      "same order as the 10% base rate the test is trying to beat. The Jaccard guard brings that to "
      f"{cal['calibrated_rule']['false_positive_rate_per_paper']:.1%}/paper. Every measured number "
      "in §2 is printed next to `fp_rate x (number of papers that went through the fuzzy channel)`.\n")
    A("**New in v2: the id-conflict veto.** Where the QIP side has arXiv ids (2025: "
      f"{rep['data_inventory']['qip']['2025']['id_coverage']:.0%}, 2026: "
      f"{rep['data_inventory']['qip']['2026']['id_coverage']:.0%}), a guarded-fuzzy match whose "
      "two ids disagree is provably wrong and is rejected. This is why the 2024→2025 and 2025→2026 "
      "pairs have a materially lower effective false-positive rate than the 2023→2024 pair, where "
      "QIP 2024 has 0% id coverage and every match must be fuzzy.\n")

    A("## 5. Timing\n")
    A("QIP N+1 deadlines fall late Sep/early Oct of year N, so the eligible arXiv window is "
      "roughly Feb(N)..Sep(N). A calendar-year top list is not the eligible pool, which "
      "mechanically caps the achievable hit rate:\n")
    A("| predictor list | papers with a date | in Feb..Sep of year N | fraction |")
    A("|---|---|---|---|")
    for k, t in rep["timing"].items():
        w = t["qip_submission_window_check"]
        A(f"| `{k}` | {w['n_with_arxiv_date']} | {w['n_in_Feb_Sep_of_year_N']} | "
          f"{(w['frac_in_window'] or 0):.0%} |")
    A("")
    A("So a perfect predictor could not score much above the fraction in the right-hand column. "
      "Read every hit rate in §2 against that ceiling, not against 100%.\n")

    A("## 6. Trend leave-one-year-out validation (task 2, fully offline)\n")
    loo = rep["trend_leave_one_year_out"]
    A(loo["design"] + "\n")
    A(f"{loo['n_topics']} topics, talks/year {loo['talks_per_year']}.\n")
    A("| model | MAE (pp) | RMSE (pp) | max abs err (pp) | Spearman vs actual | Pearson vs actual |")
    A("|---|---|---|---|---|---|")
    namemap = {"trend_linear_slope_2021_2025": "**trend** (OLS slope on 2021–2025)",
               "persistence_2025": "persistence (= 2025 share)",
               "mean_2021_2025": "mean 2021–2025"}
    for m, v in loo["models"].items():
        A(f"| {namemap[m]} | {v['MAE_pp']:.3f} | {v['RMSE_pp']:.3f} | {v['max_abs_err_pp']:.2f} | "
          f"{v['spearman_vs_actual']:.3f} | {v['pearson_vs_actual']:.3f} |")
    A("")
    A(f"Best by MAE: **{namemap[loo['best_model_by_MAE']]}**. "
      f"Per-topic winner tally: {loo['per_topic_winner_tally']}. "
      f"Direction-of-change accuracy of the trend model (does it get the sign of the 2025→2026 "
      f"move right?): {loo['direction_of_change_accuracy']['n_correct']}/"
      f"{loo['direction_of_change_accuracy']['n_topics_scored']} = "
      f"{(loo['direction_of_change_accuracy']['accuracy'] or 0):.0%}.\n")
    A("Rolling one-step-ahead (same exercise at earlier held-out years):\n")
    A("| held-out year | train | trend MAE | persistence MAE | mean MAE | trend ρ | persistence ρ |")
    A("|---|---|---|---|---|---|---|")
    for y, r in loo["rolling_one_step_ahead"].items():
        A(f"| {y} | {r['train_years'][0]}–{r['train_years'][-1]} | {r['trend_MAE_pp']:.3f} | "
          f"{r['persistence_MAE_pp']:.3f} | {r['mean_MAE_pp']:.3f} | {r['trend_spearman']:.3f} | "
          f"{r['persistence_spearman']:.3f} |")
    A("")
    A("Largest single-topic misses of the trend model:\n")
    worst = sorted(loo["per_topic"],
                   key=lambda r: -abs(r["pred_2026_trend_pct"] - r["actual_2026_pct"]))[:8]
    A("| topic | 2025 | trend pred 2026 | actual 2026 | trend err (pp) | persistence err (pp) |")
    A("|---|---|---|---|---|---|")
    for r in worst:
        A(f"| `{r['topic']}` | {r['shares_pct']['2025']:.2f} | {r['pred_2026_trend_pct']:.2f} | "
          f"{r['actual_2026_pct']:.2f} | "
          f"{r['pred_2026_trend_pct'] - r['actual_2026_pct']:+.2f} | "
          f"{r['pred_2026_persistence_pct'] - r['actual_2026_pct']:+.2f} |")
    A("")

    A("## 7. Caveats that survive v2\n")
    A("- **OpenAlex citation counts are as-of-today (late July 2026), not as-of the QIP submission "
      "deadline.** This is a reverse-causality risk in the strict sense: a paper can be highly cited "
      "*because* it was a QIP talk. The 2023→2024 pair is the worst affected (2.5 years of "
      "post-decision accumulation); 2025→2026 is the least affected but also the least mature "
      "ranking. Any hit rate here is an upper bound on what a real-time predictor would have "
      "achieved.")
    A("- **SciRate 2023 window skew.** `top_2023.json` is 41 papers from a single Wayback snapshot "
      "taken 2024-02-29 on a trailing-365d window, so it really covers ~Mar-2023..Feb-2024 and "
      "under-represents Jan/Feb 2023. K=25 is the deepest honest cut; K=50/100 do not exist.")
    A("- **QIP 2024 id coverage is 0/114.** Every match in the two `->qip2024` pairs is fuzzy, so "
      "those two rows carry the full ~1%/paper residual false-positive rate and get no benefit from "
      "the id-conflict veto. They are the least trustworthy rows in §2.")
    A("- **QIP 2025/2026 id coverage is ~79%.** A predictor paper whose QIP talk is one of the "
      "~21% without an id can only be caught by fuzzy title matching, so the measured hit rates for "
      "those pairs are *floors*, not point estimates. Scaling by 1/coverage is the crude correction; "
      "it is reported per-pair in `hindcast.json` only implicitly (hits_exact_id vs hits_fuzzy).")
    A("- **Merged talks**: talk entries ≠ talk slots. A paper in a merged slot counts as accepted, "
      "which is right for this question but means denominators built from slot counts would be wrong.")
    A("- **Population mismatch.** Neither SciRate scites nor OpenAlex citations select for the QIP "
      "submission pool. Software papers (Qiskit), reviews and hardware demos sit high on the "
      "OpenAlex lists and were never QIP submissions; conversely many QIP talks are low-citation "
      "technical results. A low hit rate is partly a statement about population overlap, not only "
      "about predictive power.")
    A("- **Synthetic recall.** No positive control exists that was not constructed by perturbing "
      "real titles, so the 98% recall figure is optimistic — real preprint-to-program retitling is "
      "not modelled.")
    A("- **The lag-0 placebo is not perfectly clean for SciRate 2023.** `scirate2023_x_qip2023` "
      "shows 3 headline-rule hits; QIP 2023 ran in Feb 2023 and the SciRate 2023 window starts "
      "~Mar 2023, so some of those are arXiv postings that *followed* a real QIP 2023 talk rather "
      "than false positives. The measured 0.6%/paper residual FP rate is therefore an "
      "over-estimate, which makes every 'expected fake hits' figure in §2 conservative.")
    A("- **Only one SciRate year exists.** The headline result rests on a single pair "
      "(2023→2024, n=41). It is highly significant *within* that pair, but it is one year, and "
      "SciRate 2024/2025 remain uncollectable, so there is no replication.\n")

    A("## 8. Decision: what this does and does not change\n")
    A(DECISION_MD)

    with open(os.path.join(OUT_DIR, "hindcast.md"), "w") as f:
        f.write("\n".join(L))


if __name__ == "__main__":
    main()
