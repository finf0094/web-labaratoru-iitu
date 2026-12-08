"""Reproducible literature search for PW8 (PRISMA 2020).

Runs the Boolean queries below against the OpenAlex API (journal articles,
conference papers, preprints; 2015-2026) and the arXiv API, and saves every
record with its abstract to records_raw.json. Run: python3 openalex_search.py
"""
import json
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).parent
# One query per concept combination, matched against titles and abstracts
# (OpenAlex filter title_and_abstract.search; stemmed, Boolean AND/OR/quotes).
OPENALEX_QUERIES = {
    "Q1": '("online exam" OR "online examination" OR "e-exam" OR "remote exam") AND (proctoring OR invigilation) AND (offline OR connectivity OR "internet connection" OR bandwidth OR disconnection)',
    "Q2": '("online exam" OR "e-assessment" OR "computer-based assessment") AND ("offline-first" OR "local-first" OR "offline mode" OR "intermittent connectivity")',
    "Q3": '(proctoring) AND ("tamper-evident" OR "hash chain" OR "audit log" OR integrity) AND (exam)',
}
ARXIV_QUERIES = {
    "A1": 'abs:proctoring AND (abs:exam OR abs:examination)',
    "A2": 'abs:"online exam" AND (abs:offline OR abs:connectivity OR abs:network)',
}
FILTER = "from_publication_date:2015-01-01,to_publication_date:2026-12-31,type:article|preprint|conference-paper|book-chapter|review"


def get(url):
    for attempt in range(6):
        try:
            with urllib.request.urlopen(url, timeout=90) as r:
                return r.read()
        except Exception:  # network hiccup: retry with backoff
            time.sleep(5 * 2 ** attempt)
    raise RuntimeError(url)


def abstract(inv):
    if not inv:
        return ""
    pos = sorted((p, w) for w, ps in inv.items() for p in ps)
    return " ".join(w for _, w in pos)


def openalex(qid, q):
    out, page = [], 1
    while True:
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode(
            {"filter": f"title_and_abstract.search:{q},{FILTER}", "per-page": 200, "page": page})
        data = json.loads(get(url))
        for w in data["results"]:
            out.append({
                "source": "OpenAlex", "query": qid, "id": w["id"], "doi": (w.get("doi") or "").replace("https://doi.org/", ""),
                "title": w.get("title") or "", "year": w.get("publication_year"), "type": w.get("type"),
                "venue": ((w.get("primary_location") or {}).get("source") or {}).get("display_name", ""),
                "authors": [a["author"]["display_name"] for a in w.get("authorships", [])],
                "cited_by": w.get("cited_by_count", 0), "abstract": abstract(w.get("abstract_inverted_index")),
                "country_codes": sorted({c for a in w.get("authorships", []) for c in a.get("countries", [])}),
                "oa_url": (w.get("open_access") or {}).get("oa_url"),
            })
        if page * 200 >= data["meta"]["count"] or not data["results"]:
            break
        page += 1
        time.sleep(0.3)
    return out


def arxiv(qid, q):
    ns = {"a": "http://www.w3.org/2005/Atom"}
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode({"search_query": q, "max_results": 300})
    root = ET.fromstring(get(url))
    out = []
    for e in root.findall("a:entry", ns):
        year = int(e.find("a:published", ns).text[:4])
        if year < 2015:
            continue
        out.append({
            "source": "arXiv", "query": qid, "id": e.find("a:id", ns).text, "doi": "",
            "title": " ".join(e.find("a:title", ns).text.split()), "year": year, "type": "preprint", "venue": "arXiv",
            "authors": [a.find("a:name", ns).text for a in e.findall("a:author", ns)], "cited_by": None,
            "abstract": " ".join(e.find("a:summary", ns).text.split()), "country_codes": [], "oa_url": e.find("a:id", ns).text,
        })
    return out


def main():
    records, counts = [], {}
    for qid, q in OPENALEX_QUERIES.items():
        r = openalex(qid, q); counts[qid] = len(r); records += r
    for qid, q in ARXIV_QUERIES.items():
        time.sleep(5)  # arXiv asks for a pause between API calls
        r = arxiv(qid, q); counts[qid] = len(r); records += r
    (HERE / "records_raw.json").write_text(json.dumps(records, ensure_ascii=False, indent=1))
    meta = {"date": time.strftime("%Y-%m-%d"), "openalex_queries": OPENALEX_QUERIES, "arxiv_queries": ARXIV_QUERIES,
            "openalex_filter": FILTER, "counts": counts, "total": len(records)}
    (HERE / "search_log.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1))
    print(json.dumps(counts), len(records))


if __name__ == "__main__":
    main()
