"""PRISMA screening for PW8: deduplication and title/abstract screening.

Stage 1 (automatic, transparent rules): a record goes on to manual screening only if its
title+abstract mentions an exam term AND a technical term about connectivity/offline work or
about the integrity of exam data. Stage 2 is manual: decisions are in manual_screening.json.
Writes screening_result.json with PRISMA counts and the included studies.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
EXAM = re.compile(r"\b(e-?exam\w*|exam\w*|assessment\w*|proctor\w*|invigilat\w*|test(s|ing)?)\b", re.I)
TECH = re.compile(r"(offline|connectivity|internet connection|network (condition|failure|disruption)|bandwidth|"
                  r"disconnect\w*|intermittent|unstable|low[- ]resource|poor internet|internet (access|problem|issue)|"
                  r"hash|tamper|audit log|blockchain|log (integrity|file)|encrypt\w*|local[- ]first|"
                  r"service worker|indexeddb|lockdown browser|safe exam browser)", re.I)


def norm(t):
    return re.sub(r"\W+", "", t.lower())[:80]


def main():
    raw = json.loads((HERE / "records_raw.json").read_text())
    seen, unique = set(), []
    for r in raw:
        keys = {norm(r["title"])} | ({r["doi"].lower()} if r["doi"] else set())
        if keys & seen:
            continue
        seen |= keys
        unique.append(r)
    no_abstract = [r for r in unique if not r["abstract"]]
    with_abs = [r for r in unique if r["abstract"]]
    stage1 = [r for r in with_abs if EXAM.search(r["title"] + " " + r["abstract"])
              and TECH.search(r["title"] + " " + r["abstract"])]
    manual = json.loads((HERE / "manual_screening.json").read_text()) if (HERE / "manual_screening.json").exists() else {}
    manual.pop("_criteria", None)
    included = [r for r in stage1 if manual.get(norm(r["title"]), {}).get("decision") == "include"]
    reasons = {}
    for r in stage1:
        d = manual.get(norm(r["title"]), {})
        if d.get("decision") == "exclude":
            reasons[d["reason"]] = reasons.get(d["reason"], 0) + 1
    counts = {
        "identified": len(raw), "by_source": {s: sum(r["source"] == s for r in raw) for s in ("OpenAlex", "arXiv")},
        "duplicates_removed": len(raw) - len(unique), "screened": len(unique),
        "excluded_no_abstract": len(no_abstract), "excluded_stage1_rules": len(with_abs) - len(stage1),
        "assessed_for_eligibility": len(stage1), "excluded_eligibility": reasons,
        "not_yet_decided": sum(1 for r in stage1 if norm(r["title"]) not in manual),
        "included": len(included),
    }
    (HERE / "screening_result.json").write_text(json.dumps(
        {"counts": counts, "stage1": [{"key": norm(r["title"]), "year": r["year"], "title": r["title"]} for r in stage1],
         "included": included}, ensure_ascii=False, indent=1))
    print(json.dumps(counts, indent=1))


if __name__ == "__main__":
    main()
