#!/usr/bin/env python3
"""
spot_check_openalex.py -- independently verify, via the arXiv API itself
(export.arxiv.org/api/query), that a sample of works picked by
fetch_openalex.py really are quant-ph papers (primary_category == 'quant-ph'
or quant-ph is at least among the cross-listed categories).

For each target year, checks 5 papers spread across the rank list (not just
rank 1-5, so the check also covers the "long tail" of the top-100, not just
the most obviously-quantum blockbuster results).
"""
import json
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "openalex"
NS = {"atom": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}

SAMPLE_RANKS = [1, 5, 15, 40, 80]  # spread across the top-100


def fetch_arxiv_categories_bulk(arxiv_ids, retries=6):
    """One API call, comma-separated id_list, to avoid per-id rate limiting.
    NB: the comma must be percent-encoded -- export.arxiv.org's edge
    cache/WAF 429s on a literal comma in id_list but accepts %2C fine."""
    id_list = urllib.parse.quote(",".join(arxiv_ids), safe="")
    url = f"https://export.arxiv.org/api/query?id_list={id_list}&max_results={len(arxiv_ids)}"
    last_err = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "qip-campaign-spotcheck (mailto:tobias.j.osborne@gmail.com)"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                xml_bytes = resp.read()
            break
        except Exception as e:  # noqa: BLE001
            last_err = e
            time.sleep(5 * (attempt + 1))
    else:
        raise RuntimeError(f"arXiv API failed after {retries} retries: {last_err}")

    root = ET.fromstring(xml_bytes)
    out = {}
    for entry in root.findall("atom:entry", NS):
        id_url = entry.find("atom:id", NS).text  # e.g. http://arxiv.org/abs/2312.03982v2
        aid = id_url.rsplit("/", 1)[-1]
        aid = aid.split("v")[0] if "v" in aid.split("/")[-1] else aid
        # strip version suffix robustly
        m = ET.fromstring  # no-op to keep flake happy
        primary = entry.find("arxiv:primary_category", NS)
        primary_cat = primary.get("term") if primary is not None else None
        all_cats = [c.get("term") for c in entry.findall("atom:category", NS)]
        title = entry.find("atom:title", NS)
        title_text = title.text.strip() if title is not None else None
        # normalize id (strip version)
        import re as _re
        base_id = _re.sub(r"v\d+$", "", aid)
        out[base_id] = (primary_cat, all_cats, title_text)
    return out


def main():
    all_ok = True
    for year in (2023, 2024, 2025):
        path = DATA_DIR / f"top_cited_{year}.json"
        data = json.loads(path.read_text())
        papers = {p["rank"]: p for p in data["papers"]}
        sample = [papers[r] for r in SAMPLE_RANKS if r in papers]
        cats_by_id = fetch_arxiv_categories_bulk([p["arxiv_id"] for p in sample])
        print(f"\n=== {year} spot check ===")
        for p in sample:
            aid = p["arxiv_id"]
            primary_cat, all_cats, arxiv_title = cats_by_id.get(aid, (None, [], None))
            is_quant_ph = primary_cat == "quant-ph"
            cross_listed = (not is_quant_ph) and ("quant-ph" in all_cats)
            status = "PRIMARY=quant-ph" if is_quant_ph else (
                "CROSS-LISTED quant-ph (primary=%s)" % primary_cat if cross_listed
                else f"NOT quant-ph (primary={primary_cat}, cats={all_cats})"
            )
            title_match = "OK" if arxiv_title and arxiv_title.split()[0:3] == p["title"].split()[0:3] else "CHECK"
            print(f"  rank {p['rank']:3d} arxiv:{aid}  {status}  title_match={title_match}")
            print(f"           OpenAlex title: {p['title'][:70]}")
            print(f"           arXiv    title: {(arxiv_title or '')[:70]}")
            if not (is_quant_ph or cross_listed):
                all_ok = False
        time.sleep(3)  # be polite between yearly batches
    print("\nALL SAMPLES quant-ph (primary or cross-listed):", all_ok)


if __name__ == "__main__":
    main()
