# 5. Task 4: Final review and quality check

After the revision plan I self-reviewed the v3 text from Section 4 and the parts of v2 that stay unchanged (Table 9).

## 5.1 Checklist

: Table 9. Quality-check checklist for version v3

| Area | Check | Result | Action |
|----------|----------------------|----------------------|-------------------|
| Grammar, spelling | Agreement, typos | “344 … тестов” → “344 … теста” | Fixed |
| Grammar, spelling | Russian spell check (LibreOffice, ru_RU) | Not yet run on the final file | Before submission |
| Formatting | Decimal separator; author line | Mixed comma/point; mixed name order; empty highlight mark | Comma; surname order; removed |
| Formatting | Captions | Box plot, dots and threshold lines not explained | New captions |
| Terminology | One term per concept | Several synonyms (Table 10) | Glossary applied |
| Referencing | Sources for all borrowed numbers | All 35 sources cited at least once; every statistic in §1–2 has a citation | — |
| Referencing | Reference data and style | 21 DOIs verified in OpenAlex; style problems (Table 11) | Fixed |
| Logical flow | RQ → method → result → conclusion | RQ1–RQ3 traceable; the load test S12 answers no RQ | Present S12 as a supplementary capacity check |
| Logical flow | Abstract and §5 claim only results | Yes after R1-1, R1-10 | Re-check after re-run |
| Feedback | All 26 items decided and placed | Yes (Tables 6, 8); 6 wait for data | Re-check after re-run |
| Numbers | Totals reconcile | Not yet: 31 vs 32 runs | Per-scenario list from logs |
| Originality | Text matching, citation self-check | See 5.4; no score claimed | Before submission |

## 5.2 Terminology and references

: Table 10. Terminology in v3 (variants in v2, translated → one term)

| Concept | Variants in v2 | Term in v3 |
|---------------|------------------------------|-------------------------|
| Hash-chained record | “event journal”, “journal on a hash chain”, “journal with change detection”, “chain” | *event journal*; “tamper-evident” defined once |
| No network | “break”, “loss of connection”, “no network” | *loss of connection*; *server unreachable* only for S5 |
| Saved answer | “confirmed”, “saved” | *committed answer* (transaction completed) |
| Signature | “MAC”, “HMAC”, `mac` | *HMAC*; `mac` only as a field name |

All 21 DOIs in the draft resolve in OpenAlex to the cited work. Table 11 lists the differences found.

: Table 11. Reference problems in draft v2 and fixes

| Draft ref. | Problem | Fix in v3 |
|------|-------------------------------|------------------------|
| 1 | OpenAlex year 2023 (online first); draft 2024, vol. 22(2) | Keep the volume year 2024 |
| 9 | DOI contains “2024”, draft gives 2025 | Correct (OpenAlex: 2025) |
| 12 | OpenAlex: volume 90, issue 1; draft “1”; Ukrainian title only | “1(90)”; English title in brackets |
| 5 | Russian title only | English title in brackets |
| 16, 24 | No DOI or URL; ref. 24 pages 317–333, OpenAlex 317–334 | Add URLs; pages 317–334 |
| 13, 20 vs 17, 29, 34 | All authors vs “et al.” | Up to three authors in full, otherwise “et al.” |

The references of this lab report were checked the same way: each DOI was looked up in OpenAlex, and the three course handouts are cited as documents provided for the lab.

## 5.3 Plagiarism check and citation

**Tool.** The final Russian v3 should go through the university's text-matching service (for Russian texts, a service such as Antiplagiat or StrikePlagiarism; Turnitin for English) before submission. I did not run such a tool in this work, so **no similarity score is reported**. A comparative test of such tools found that they detect copy-paste well but often miss paraphrased or translated text [@foltynek2020]; since our literature review summarises English sources in Russian, a low score would not prove originality by itself. **Citation self-check (done):** every factual sentence in §1–2 was compared with its source number; no direct quotation lacks quotation marks; vendor-based statements now say “according to the vendor documentation (accessed …)”, and “no existing system combines …” becomes “none of the ten platforms we examined”.

## 5.4 Effect of the revision on the checklist

![Figure 5. MOOSE checklist score by part, draft v2 vs planned v3 (Yes = 1, Partly = 0.5, No = 0; N/A excluded)](figures/fig5_moose_scores.png){width=72%}

The MOOSE score rises from 36 % (v2) to 83 % (planned v3) of the 32 applicable items, with the largest gains in conclusions and methods. Search strategy stays the weakest part (69 %): the analogue comparison remains a documented narrative comparison, and contact with vendors stays “No”, stated as a limitation. The score measures reporting completeness, not the quality of the system, and the v3 values become real only after the re-run results are inserted.
