"""Builds ../references.json (CSL-JSON) for PW8: the 43 included studies (from the search records)
plus the methodological sources, whose metadata is taken from OpenAlex by DOI."""
import json
import re
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent
METHOD_DOIS = {
    "page2021prisma": "10.1136/bmj.n71",
    "stroup2000moose": "10.1001/jama.283.15.2008",
    "braun2006": "10.1191/1478088706qp063oa",
    "kleppmann2019": "10.1145/3359591.3359737",
    "nigam2021": "10.1007/s10639-021-10597-x",
    "coghlan2021": "10.1007/s13347-021-00476-1",
    "schneier1999": "10.1145/317087.317089",
    "newton2024": "10.1007/s10805-023-09485-5",
    "yoderhimes2022": "10.3389/feduc.2022.881449",
    "nurpeisova2023": "10.3390/computation11060120",
    "shaushenova2021": "10.31489/2021ped4/83-91",
}
EXTRA = [
    {"id": "kitchenham2007", "type": "report", "title": "Guidelines for performing systematic literature reviews in software engineering (EBSE Technical Report EBSE-2007-01, version 2.3)",
     "author": [{"family": "Kitchenham", "given": "Barbara"}, {"family": "Charters", "given": "Stuart"}],
     "publisher": "Keele University and Durham University", "issued": {"date-parts": [[2007]]}},
    {"id": "priem2022openalex", "type": "article", "title": "OpenAlex: A fully-open index of scholarly works, authors, venues, institutions, and concepts",
     "author": [{"family": "Priem", "given": "Jason"}, {"family": "Piwowar", "given": "Heather"}, {"family": "Orr", "given": "Richard"}],
     "container-title": "arXiv", "number": "2205.01833", "DOI": "10.48550/arXiv.2205.01833", "issued": {"date-parts": [[2022]]}},
    {"id": "zholdygaliev2026draft", "type": "manuscript", "title": "Сохранность ответов на онлайн-экзаменах при нестабильном интернете: архитектура local-first с журналом событий на хеш-цепочке и её экспериментальная оценка [Preserving answers in online exams under unstable internet: a local-first architecture with a hash-chained event log and its experimental evaluation]",
     "author": [{"family": "Zholdygaliev", "given": "S."}, {"family": "Kulush", "given": "A."}, {"family": "Yermukhan", "given": "R."}, {"family": "Kamalova", "given": "S."}],
     "publisher": "International Information Technology University", "note": "Unpublished manuscript", "issued": {"date-parts": [[2026]]}},
]


def split_name(n):
    parts = n.replace(",", " ").split()
    if len(parts) == 1:
        return {"literal": n}
    # "Rajesh D" style: trailing initials -> family name is the first word
    if all(len(p.rstrip(".")) <= 2 and p[0].isupper() for p in parts[1:]):
        return {"family": parts[0], "given": " ".join(parts[1:])}
    return {"family": parts[-1], "given": " ".join(parts[:-1])}


def get(url):
    for a in range(5):
        try:
            return json.loads(urllib.request.urlopen(url, timeout=60).read())
        except Exception:
            time.sleep(3 * 2 ** a)
    raise RuntimeError(url)


def csl_from_openalex(key, w):
    loc = (w.get("primary_location") or {})
    src = (loc.get("source") or {})
    b = w.get("biblio") or {}
    t = {"article": "article-journal", "review": "article-journal", "preprint": "article",
         "book-chapter": "chapter", "conference-paper": "paper-conference"}.get(w.get("type"), "article-journal")
    if t == "article-journal" and src.get("type") == "conference":
        t = "paper-conference"
    item = {"id": key, "type": t, "title": re.sub(r"\s+", " ", w.get("title") or "").strip(),
            "author": [split_name(a["author"]["display_name"]) for a in w.get("authorships", [])][:20],
            "container-title": src.get("display_name", ""), "issued": {"date-parts": [[w.get("publication_year")]]}}
    if b.get("volume"): item["volume"] = b["volume"]
    if b.get("issue"): item["issue"] = b["issue"]
    if b.get("first_page"):
        item["page"] = b["first_page"] + ("–" + b["last_page"] if b.get("last_page") and b["last_page"] != b["first_page"] else "")
    doi = (w.get("doi") or "").replace("https://doi.org/", "")
    if doi: item["DOI"] = doi
    elif loc.get("landing_page_url"): item["URL"] = loc["landing_page_url"]
    return item


def main():
    items = []
    for key, doi in METHOD_DOIS.items():
        items.append(csl_from_openalex(key, get(f"https://api.openalex.org/works/doi:{doi}")))
        time.sleep(0.2)
    rows = json.loads((HERE / "extraction.json").read_text())
    raw = {r["id"]: r for r in json.loads((HERE / "records_raw.json").read_text())}
    for r in rows:
        key = re.sub(r"[^a-z0-9]", "", r["id"].lower())  # e.g. "rajesh2025"
        rec = next(x for x in raw.values() if x["title"] == r["title"])
        w = get(rec["id"].replace("https://openalex.org/", "https://api.openalex.org/works/")) if rec["source"] == "OpenAlex" else None
        it = csl_from_openalex(key, w)
        r["key"] = key
        items.append(it)
        time.sleep(0.2)
    # Manual corrections where OpenAlex author names are merged, non-Latin or compound surnames.
    fix = {
        "hashmi2020": [{"family": "Hashmi", "given": "Muhammad Suleman Sadiq"}, {"family": "Tabassum", "given": "Afifa"},
                       {"family": "Ali", "given": "Sobia"}, {"family": "Ambreen", "given": "Faiza"}],
        "beevi2025": [{"family": "Hajiram Beevi", "given": "J."}],
        "elza2025": [{"literal": "Priyagung Elza Y."}, {"family": "Cahyani", "given": "Niken Dwi Wahyu"}, {"family": "Suryani", "given": "Vera"}],
        "tamayo2026": [{"family": "Tamayo Quintero", "given": "Juan David"}, {"family": "Vallejo Córdoba", "given": "Silvana Lorena"},
                       {"family": "Vásquez Claros", "given": "Javier Stiven"}],
    }
    for it in items:
        if it["id"] in fix:
            it["author"] = fix[it["id"]]
        if it["id"] == "sakhipov2026":
            for a in it["author"]:
                a["family"] = {"Сахипов": "Sakhipov", "Елепбергенова": "Yelepbergenova"}.get(a.get("family"), a.get("family"))
                a["given"] = {"Айвар": "Aivar"}.get(a.get("given"), a.get("given"))
        if it["id"] == "evoh2026":
            it["author"] = [{"family": "Evoh", "given": "O. P."}, {"family": "Anireh", "given": "V. I. E."},
                            {"family": "Bennett", "given": "E. O."}, {"family": "Taylor", "given": "O. E."}]
        if it["id"] == "sakhipov2026":
            it["author"][2] = {"family": "Yelepbergenova", "given": "A. U."}
            it["author"][3] = {"family": "Fedenko", "given": "A. Yu."}
            it["author"][1] = {"family": "Smagulova", "given": "L. A."}
        if it["id"] == "shiva2026":
            it["author"] = [{"literal": "Shiva"}]
    items += EXTRA
    (HERE.parent / "references.json").write_text(json.dumps(items, ensure_ascii=False, indent=1))
    (HERE / "extraction.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1))
    print(len(items), "references")


if __name__ == "__main__":
    main()
