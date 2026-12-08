# 2. Task 1: Structured review of draft v2

## 2.1 Overall assessment

The draft addresses a real local problem: in Kazakhstan a broken connection during a proctored exam can close the session and leave only the answers given before the break (draft §1, ref. 5). The idea is clear and the experiment answers the three questions in the right direction. However, the evidence is thinner than the claims: the problems are statistical (few runs, no uncertainty, a coarse measurement) and logical (the novelty and conclusion promise more than was tested). My recommendation is **major revision**.

## 2.2 Clarity of the research question (criterion a)

**Strengths.** The three questions are concrete and testable, each maps to a metric in §3.3 (*L*, *T*~d~, *T*~ui~, chain integrity) and each is answered in §4.1–4.3.

**Weaknesses.**

* **No pass criteria.** The thresholds used to judge the results — 10 s for delivery and 100 ms for local save — appear only as dashed lines in Figures 2–3 and in one sentence of §4.1 (“more than 30 times faster than the required 10 s”).
* **Questions and objectives are not aligned.** §1 also promises to compare the system with analogues and to formulate the novelty, but neither has a question or a method. The three questions cover only novelty claims 1 and 5 of the five in §2.5.
* **A key term is undefined.** The abstract says “no *confirmed* answer was lost”. In S7 the label “Answer saved” appeared 4–22 ms after the click, *before* the write, and the last answer was lost in 5 of 6 runs (§4.2). If “confirmed” means “the student saw the label”, a confirmed answer was lost.

## 2.3 Appropriateness of the methodology (criterion b)

**Strengths.** Controlled fault injection is the right design for questions about loss and latency: outage length, fault type and attack are controlled and reproducible with Playwright, Table 2 of the draft lists every scenario with its runs, all 344 tests passed, and formulas (1)–(3) define the chain exactly.

**Weaknesses.**

1. **One machine for everything.** Browser, API, database and load generator shared one 2-vCPU VM (§3.2, §4.4): latency was near zero, and the generator competed with the server (230.3 of the nominal 1 000 / 4 s = 250 requests/s).
2. **Measurement resolution.** *T*~d~ was found by polling the database every 200 ms (§3.3), so it can lag the real delivery by up to 200 ms — as much as the reported values (37–295 ms). The server's own receive time (§3.1) would give 1 ms resolution.
3. **Only a naive attack.** In S10 the value was changed with the old hash and MAC kept (§4.3), which plain SHA-256 already catches. Recomputed hashes, deleted tail events and reordering were not tested; the threat model is one sentence.
4. **Scope and reproducibility.** Chrome only, emulated camera, no video in the load test (§4.5) — listed honestly, but not carried into the abstract. Software versions, code commit and raw data location are missing.
5. **Analogue comparison.** The ten platforms (Table 1 of the draft) were compared by criteria “derived from the task” (§2.3) using vendor documents, a press release and a news site; no selection rule, search date or second coder is given, and our system is scored “+” even for proctoring and oral exams, which were not evaluated.

## 2.4 Quality of data analysis (criterion c)

**Strengths.** Figure 3 of the draft shows every measurement as a dot over a box plot, the display recommended for small samples instead of bars [@weissgerber2015]. Negative results are reported: S5 (server down, device online) took 9 945–19 133 ms, and S7 revealed the early label; both lead to recommendations in §4.5.

**Weaknesses.** No statistical method is described. With 2–6 runs per scenario the draft gives ranges and means but no intervals, and draws inferences the data cannot carry, e.g. “delivery time did not depend on the outage length” from three runs per length. Table 1 shows my consistency checks.

: Table 1. Consistency checks of the numbers in draft v2

| Check | What the draft says | Finding |
|-----------------|----------------------------|--------------------------------------|
| Number of runs | “31 runs” (abstract, §5) | Table 2 of the draft: S1–S4 15, S5 3, S6 3, S7 6, S8 3, S9 2 = 32 runs |
| Offline answers | 143 | S1–S5 give 90, S6 6, S9 8; the rest is not given per scenario |
| Local save time | median 15 ms (abstract); 17 / 13 ms (§4.4); mean 16 ms (§5) | Three statistics for one quantity |
| Mean vs median, S3 | 55–295 ms, mean 137 ms | For *n* = 3 the middle value is 3·mean − min − max = 61 ms |
| Scenarios | “ten scenarios” (§2.5) | Table 2 has S1–S12 |
| Load rate | 14 958 requests, 65 s, 230.3 req/s | 14 958 / 65 = 230.1; nominal 250 req/s |

**Figures.** Figure 2 of the draft (reproduced as Figure 2) correctly uses a log scale and shows each run, but the label “Requirement: 10 s” covers the S5 points, and the caption does not say that a dot is one run. In Figure 1 of the draft the header “:Sync loop” overflows its box; Figure 3 does not define the box and whiskers.

![Figure 2. Figure 2 of the reviewed draft v2, reproduced unchanged (labels in Russian): delivery time after reconnection, log scale; dots — answers on the server (*T*~d~), squares — “Everything saved” in the interface (*T*~ui~); groups — outage 10, 30, 60, 120 s and server unreachable 60 s. Source: [@draft2026]](figures/draft_fig2_delivery.png){width=62%}

## 2.5 Relevance of the conclusions (criterion d)

**Strengths.** The second paragraph of §5 follows from the data: no answer was lost in the reported runs, delivery was fast, the tested tampering was detected, and two defects were found. The recommendations (§4.5) are useful for any local-first exam system.

**Weaknesses.** The first paragraph of §5 states that “proctoring runs on the device independently of network speed … and the oral answer is recorded locally and is not lost when the call breaks” as the novelty of the work. None of this was measured. The claim that “no existing system combines …” rests on the vendor-document table, and §2.4 calls modifying existing systems “impossible”, although some are open source. Implications for universities (e.g., review workload from broken chains) and privacy of the local video buffer are not discussed.

## 2.6 Summary and MOOSE checklist

: Table 2. Structured review summary by assignment criterion

| Criterion | Rating | Strengths | Weaknesses | Improvement |
|-----------|--------|-------------------|----------------------|----------------------|
| a. Research question | Adequate | Concrete, testable, one metric each | No thresholds; objectives without RQs; “confirmed” undefined | RQs with criteria (4.4 a) |
| b. Methodology | Adequate | Fault injection; scenario table; 344 tests | One VM; 200 ms polling; naive attack; no versions | Server timestamps; second VM; S10b–d |
| c. Data analysis | Weak | Dots on box plot; negative results shown | 2–6 runs, no uncertainty; mean vs median; totals | Median, range, coverage; ≥ 20 runs |
| d. Conclusions | Adequate / weak | Recommendations follow from data | Untested features as results | Separate evaluated and designed |

Table 3 is the completed MOOSE checklist. The last column is the status planned for v3 (filled after Section 4).

: Table 3. MOOSE checklist applied to draft v2 (§ — section of the draft; v3 — planned status)

| # | MOOSE item | v2 | Location in draft v2 and comment | v3 |
|----|-----------------|-------|---------------------------------|-------|
| | ***Background*** | | | |
| 1 | Problem definition | Yes | Abstract; §1 ¶1–2 (session closed, answers lost; 1 Mbit/s in Kazakhstan) | Yes |
| 2 | Hypothesis statement | Partly | §1 ¶3: three questions, no hypotheses or thresholds (10 s, 100 ms only in Figs 2–3) | Yes |
| 3 | Description of study outcomes | Partly | §3.3: L, T_d, T_ui, t_save; load metrics first appear in §4.4 | Yes |
| 4 | Type of exposure or intervention | Yes | §3.2: offline context, blocked /api, DevTools throttling | Yes |
| 5 | Type of study design | Partly | Lab experiment, but design, run order and run count not justified | Yes |
| 6 | Study population | Partly | No people; one exam of 8 single-choice questions (§3.2); representativeness not discussed | Partly |
| | ***Search strategy*** | | | |
| 7 | Qualifications of searchers | N/A | Narrative review, not a systematic synthesis | N/A |
| 8 | Search strategy, period, keywords | No | §2.3: no keywords or period; only access dates of web refs | Partly |
| 9 | Effort to include all studies | No | No inclusion rule for the ten platforms | Partly |
| 10 | Databases searched | No | Not stated | Yes |
| 11 | Search software | N/A | No database search software used | N/A |
| 12 | Hand searching | No | Not reported | Yes |
| 13 | Citations located and excluded | No | No list of platforms considered and excluded | Partly |
| 14 | Non-English articles | Partly | Russian ref. 5, Ukrainian ref. 12; method not stated | Yes |
| 15 | Abstracts and unpublished studies | Partly | Vendor pages, press release, news site; weight not stated | Yes |
| 16 | Contact with authors | No | No contact with vendors | No |
| | ***Methods*** | | | |
| 17 | Relevance of studies assembled | Partly | K1–K5 “derived from the task” (§2.3), i.e. from own design | Yes |
| 18 | Rationale for selection and coding | Partly | +/±/– scale defined; most cells without a source | Yes |
| 19 | Documentation of coding | No | One implicit coder, no second rater | Partly |
| 20 | Assessment of confounding | No | Shared VM, warm cache, run order, Chrome only | Partly |
| 21 | Assessment of study quality | Partly | 344 tests (§3.2); source quality not graded | Yes |
| 22 | Assessment of heterogeneity | Partly | Ranges only; S3 mean pulled by one run | Yes |
| 23 | Description of statistical methods | No | None; min–max, means, medians, percentiles mixed | Yes |
| 24 | Appropriate tables and graphics | Yes | Tables 1–3, Figs 1–3; minor defects (R1-12) | Yes |
| | ***Results*** | | | |
| 25 | Descriptive table per study | Yes | Tables 1–2; Table 2 lacks answers per scenario | Yes |
| 26 | Sensitivity testing | Partly | Outage length varied; back-off, device, exam size not | Partly |
| 27 | Statistical uncertainty | No | No intervals or bounds | Yes |
| | ***Discussion*** | | | |
| 28 | Quantitative assessment of bias | No | 200 ms polling; same-host latency not discussed | Partly |
| 29 | Justification for exclusion | No | No excluded platforms listed | Partly |
| 30 | Quality of included studies | Partly | §2.1 appraises refs. 15–17; vendor texts not appraised | Yes |
| | ***Conclusions*** | | | |
| 31 | Alternative explanations | Partly | S5, S7 explained; S1–S4 differences not checked | Yes |
| 32 | Generalization of conclusions | No | §5 states untested features as results | Yes |
| 33 | Guidelines for future research | Yes | §4.5 recommendations; §5 real networks, browsers | Yes |
| 34 | Disclosure of funding | No | No funding or conflict statement | Yes |

Of the 32 applicable items, 5 are fully reported, 13 partly and 14 not at all. The pattern is clear: the draft reports *what* was found but not *how* the evidence was collected and how certain it is.
