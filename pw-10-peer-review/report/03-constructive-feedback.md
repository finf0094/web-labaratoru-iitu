# 3. Task 2: Constructive feedback to the authors

This is the feedback letter I sent to the lead author as Reviewer 1. It follows the order of the Peer Review Guidelines [@prg]: positive points first, then the main issues, then minor ones, mostly as questions. IDs (R1-*n*) are reused in Section 4.

## 3.1 The letter

*Dear Serik, Ravil and Sofia, thank you for draft v2. I read it once without notes and once with the checklists. As one reader, here is what worked for me and what I think will make the article stronger.*

**What works well**

* *I like how the problem is grounded in a real Kazakh case: the rule that only answers given before the break are graded (§1) shows at once why the work matters.*
* *I was impressed by the honesty of §4.1–4.2: the early “Answer saved” label and the slow delivery when only the server is down are reported as findings, with causes and fixes.*
* *The metrics are defined once and used consistently, and Table 2 lists every scenario with its runs, so another team could repeat the experiment.*

**If you only have time for three things**

1. **Match the claims to the evidence (R1-1).** The experiment tests novelty claims 1 and 5, but §5 presents on-device proctoring, the risk model and local oral recording as achieved. Could the novelty be split into “evaluated in this paper” and “designed, evaluation planned”?
2. **Show how certain the numbers are (R1-2, R1-3, R1-17).** With three runs per outage length, how sure can we be that delivery “does not depend on outage length”? Could each cell give the median, the range and the number of runs (format in 3.2)? *T*~d~ is polled every 200 ms — could the server receive time be used instead?
3. **State the threat model and test more than one attack (R1-11).** Who is the attacker in S10, and what happens if they recompute the hash or delete the last unsent events?

**Other questions**

* *R1-4.* When I added the runs in Table 2 for S1–S9, I got 32; the abstract says 31. Which run is not counted, and how are the 143 answers split by scenario?
* *R1-5, R1-6.* The load generator shared the 2-vCPU VM with the server; 230.3 of the nominal 250 requests/s were reached. Which side was the bottleneck? And how was the video share (24 %, 11 attempts) measured — could it get a row in Table 2?
* *R1-9, R1-16.* How were the ten platforms chosen, and on what date were the documents read? Is our “+” for proctoring and oral exams measured or designed? What evidence led to the word “impossible” in §2.4?
* *R1-10.* What does “confirmed answer” mean? In S7 a student may have seen a confirmation for an answer that was then lost.

**Minor issues (patterns)**

* *Numbers (R1-14):* decimal comma in §1 (“29,9 %”), point in §4.4 (“230.3”, “3.1 из 13 МБ”); “ten scenarios” vs S1–S12; author names in two different orders.
* *Grammar:* “все 344 модульных и интеграционных тестов” — after 344 the noun should be “теста”.
* *Figures (R1-12) and references (R1-13):* overlapping label in Figure 2; the “et al.” rule changes between entries (refs. 13 and 20 vs 17, 29, 34); ref. 12 lacks its issue number. Section 5.3 lists what I checked.

*These are the points that gave me the most trouble as a reader; you know the system better and may have good reasons for some choices. I am happy to help with the re-runs. — Askhat*

## 3.2 Practical improvements and resources

**Reporting format for small samples.** With three independent runs, the chance that all three fall on one side of the true median is 2 × 0.5³ = 0.25, so the range [min; max] covers the median with probability 75 %; with six runs the coverage is 1 − 2 × 0.5⁶ = 96.9 %. This needs no normality assumption, which matters for latencies with outliers [@hoefler2015]. Proposed cell format:

> S3, *T*~d~: **61 ms** (range 55–295; *n* = 3; the range covers the median with 75 % probability)

With ≥ 20 runs a bootstrap interval can be added. For “0 of *n*” results the 95 % upper bound is about 3/*n* (“rule of three”). For tampering, add S10b (hash recomputed, old MAC), S10c (last events deleted) and S10d (events swapped). Table 4 lists sources for each suggestion.

: Table 4. Resources suggested to the authors

| Problem | Resource | What it helps with |
|--------------|-------------------|-----------------------------|
| Few runs, no uncertainty | [@hoefler2015; @georges2007; @kalibera2013] | Medians, nonparametric CIs, number of repetitions |
| Interval for a median | [@efron1993] | Percentile bootstrap |
| “0 of *n*”, “3 of 3” | [@hanley1983; @clopper1934] | Bounds for proportions |
| Small-sample figures | [@weissgerber2015] | Dot plots instead of bars |
| Hash-chain threat model | [@schneier1999; @crosby2009] | Detection limits, truncation |
| Reporting a synthesis | [@moose_form; @stroup2000] | Search date, selection, coding |

## 3.3 Check of the letter against the Peer Review Guidelines

: Table 5. Compliance of the feedback letter with the Peer Review Guidelines [@prg]

| Guideline | Status | How it was applied |
|-------------------------|--------|----------------------------------|
| Read once for a sense of the paper, take notes | Yes | First reading without comments |
| About an hour per review | Partly | The letter fits; the MOOSE table took longer |
| Start with positives, friendly tone | Yes | Three specific strengths open the letter |
| Ask questions about claims, evidence, organisation, words | Yes | Most comments are questions; “impossible”, “confirmed” questioned, not replaced |
| Look for patterns | Yes | Statistics reported three ways; decimals; “et al.” rule |
| Beware of taking over | Partly | No sentences rewritten in the letter; in Section 4 I rewrite as co-author |
| Major issues first, minor last; prioritise | Yes | “Three things” first, minor patterns last |
| Address the writer's concerns first | N/A | No list of authors' concerns came with the draft |
| Neutral language, no verdicts | Yes | Reader reactions (“When I added the runs, I got 32”) |
| Explicit organisation | Yes | Bold headings, numbering, IDs |
| Refer to resources | Yes | Table 4 |
| Say you are one reader | Yes | “As one reader…” |

The course report on peer evaluation adds that bias towards friends must be controlled [@singh_peer]; inside one team anonymity was impossible, so I relied on checklists and number checks instead.
