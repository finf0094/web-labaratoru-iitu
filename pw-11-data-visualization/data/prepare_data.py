"""PW11 dataset preparation (cleaning and preprocessing).

Input 1 (secondary data, OpenAlex/arXiv): ../pw-08-systematic-review/search/records_raw.json — 544 records
found by the PW8 literature search on online exams, proctoring, connectivity and record integrity.
Input 2 (secondary data from the team article, Tables 2–3 and section 4): experiment results typed in below.

Cleaning steps for input 1 (all logged to data/cleaning_report.json):
 1. remove duplicates (same DOI, or the same normalised title);
 2. standardise formats: year -> int, type labels -> 5 classes, venue/author strings trimmed;
 3. missing values: abstract -> flag has_abstract (kept), venue -> "unknown", countries -> "n/r",
    citations of arXiv records (not reported) -> left empty (NaN), not set to 0;
 4. derived variables: n_authors, title_words, abstract_words, has_doi, open_access, kz_author,
    included_pw8 (the 43 studies of the PW8 review) and pw8_theme.
Outputs: data/literature_records.csv, data/experiment_results.csv, data/cleaning_report.json
"""
import json
import re
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
PW8 = HERE.parent.parent / "pw-08-systematic-review" / "search"


def norm(t):
    return re.sub(r"\W+", "", str(t).lower())[:80]


def literature():
    raw = json.loads((PW8 / "records_raw.json").read_text())
    df = pd.DataFrame(raw)
    report = {"records_raw": len(df)}
    df["doi"] = df["doi"].fillna("").str.lower().str.strip()
    df["tkey"] = df["title"].map(norm)
    seen, keep = set(), []
    for _, r in df.iterrows():
        keys = {r.tkey} | ({r.doi} if r.doi else set())
        keep.append(not (keys & seen))
        seen |= keys
    df = df[keep].copy()
    report["duplicates_removed"] = report["records_raw"] - len(df)
    df["year"] = df["year"].astype(int)
    df["type"] = df["type"].replace({"article": "journal article", "conference-paper": "conference paper",
                                     "book-chapter": "book chapter", "preprint": "preprint", "review": "review"})
    df["venue"] = df["venue"].fillna("").str.strip().replace("", "unknown")
    df["title"] = df["title"].str.strip()
    df["has_abstract"] = df["abstract"].fillna("").str.len() > 0
    report["missing_abstract"] = int((~df["has_abstract"]).sum())
    df["countries"] = df["country_codes"].map(lambda c: ",".join(c) if c else "n/r")
    report["missing_country"] = int((df["countries"] == "n/r").sum())
    df["cited_by"] = pd.to_numeric(df["cited_by"], errors="coerce")
    report["missing_citations_arxiv"] = int(df["cited_by"].isna().sum())
    df["n_authors"] = df["authors"].map(len)
    df["title_words"] = df["title"].str.split().map(len)
    df["abstract_words"] = df["abstract"].fillna("").str.split().map(len)
    df["has_doi"] = df["doi"] != ""
    df["open_access"] = df["oa_url"].notna()
    df["kz_author"] = df["country_codes"].map(lambda c: "KZ" in c)
    ex = {r["title"]: r for r in json.loads((PW8 / "extraction.json").read_text())}
    df["included_pw8"] = df["title"].isin(ex)
    df["pw8_theme"] = df["title"].map(lambda t: ex[t]["theme"] if t in ex else "")
    cols = ["source", "query", "id", "doi", "title", "year", "type", "venue", "n_authors", "countries", "kz_author",
            "cited_by", "has_abstract", "abstract_words", "title_words", "has_doi", "open_access", "included_pw8",
            "pw8_theme", "abstract"]
    df[cols].to_csv(HERE / "literature_records.csv", index=False)
    report["records_clean"] = len(df)
    return report


def experiment():
    # Team article (Zholdygaliev, Kulush, Yermukhan, Kamalova, 2026), Table 3 and section 4.2:
    # delivery time T_d and UI confirmation time T_ui after the connection returns, min / max / mean (ms).
    rows = [
        ("S1", "Connection lost 10 s", 3, 15, 0, 78, 278, 210, 161, 285, 242),
        ("S2", "Connection lost 30 s", 6, 30, 0, 37, 290, 210, 176, 299, 260),
        ("S3", "Connection lost 60 s", 3, 15, 0, 55, 295, 137, 241, 302, 267),
        ("S4", "Connection lost 120 s", 3, 15, 0, 43, 62, 55, 231, 257, 247),
        ("S5", "Server unreachable 60 s", 3, 15, 0, 9945, 19133, 14772, 10135, 19139, 14901),
        ("S6", "Reload without network", 3, 6, 0, 51, 75, None, None, None, None),
        ("S7", "Reload at the moment of answering", 6, None, 5, None, None, None, None, None, None),
        ("S8", "Tab closed and reopened", 3, None, 0, 539, 569, None, None, None, None),
        ("S9", "Slow network (2000 ms, 51 kbit/s)", 2, 8, 0, None, None, None, None, None, None),
        ("S10", "Answer changed in IndexedDB (tamper)", 3, None, 0, 335, 346, None, None, None, None),
    ]
    # S7: 'lost' = runs in which the last, not yet confirmed answer was lost (5 of 6);
    # S10: times are the server's detection time of the changed event (detected in 3 of 3 runs).
    cols = ["scenario", "description", "runs", "offline_answers", "lost", "td_min_ms", "td_max_ms", "td_mean_ms",
            "tui_min_ms", "tui_max_ms", "tui_mean_ms"]
    pd.DataFrame(rows, columns=cols).to_csv(HERE / "experiment_results.csv", index=False)


if __name__ == "__main__":
    rep = literature()
    experiment()
    (HERE / "cleaning_report.json").write_text(json.dumps(rep, indent=1))
    print(rep)
