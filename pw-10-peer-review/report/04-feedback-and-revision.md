# 4. Task 3: Feedback received, categorisation and revision

Here I change roles: I am a co-author who receives feedback on draft v2 and plans version v3.

## 4.1 Feedback received

* **Reviewer 1 (R1)** — my review from Sections 2–3: 17 items.
* **Reviewer 2 (R2) — simulated.** I wrote these comments for the exercise in the role of an external security and systems reviewer; where R2 refers to the code, I checked it in our repository. Shortened:

> *R2 (simulated).* The paper is clear and the experiment useful; my concerns are the security argument and reporting. (1) There is no explicit threat model. §4.3 says the key “can be extracted from browser memory”, but the implementation keeps it as a non-extractable `CryptoKey`: it cannot be exported, yet a student with developer tools can still call `crypto.subtle.sign` with it. (2) A hash chain cannot show that the last unsent events were deleted. (3) “Sealed before the deadline” — by whose clock? (4) Browsers can evict IndexedDB. (5) Report versions, commit and raw data. (6) The energy cost of on-device proctoring is not measured. (7) A baseline system would show the benefit. (8) The abstract is long. (9) A local video buffer raises privacy questions.

## 4.2 Categorisation into actionable items

Severity: **critical** — the main conclusion is unsupported until fixed; **major** — affects validity or reproducibility; **minor** — presentation. Decision: *accept*, *partly* (problem accepted, limited action) or *reject* (with a reason).

: Table 6. Feedback categorisation (R1-*n* — my review; R2-*n* — simulated Reviewer 2)

| ID | Comment | Cat. | Decision | Planned action | Draft § |
|-------|----------------------|--------|---------|--------------------|-------|
| R1-1 | Novelty claims 2–4 untested but stated as results in §5 | critical | accept | Split novelty: evaluated (1, 5) vs designed (2–4) | Abs; 2.5; 5 |
| R1-2 | 2–6 runs, no uncertainty; independence of outage length not tested | critical | accept | Median, range, coverage, bounds; 20 runs for S1–S5 | 3.3; 4.1 |
| R1-3 | Save time: median 15, medians 17/13, mean 16 ms | major | accept | One statistic everywhere from raw data | Abs; 4.4; 5 |
| R1-4 | 32 runs in Table 2 vs 31 in text; answers per scenario missing | major | accept | Add “answers” column to Table 2 | 3.3 |
| R1-5 | All parts on one VM; 230 of 250 req/s | major | partly | Report CPU; second VM in re-run | 3.2; 4.4 |
| R1-6 | No video in load test; video share not in Table 2 | major | accept | Add scenario row; state scope | 3.3; 4.4 |
| R1-7 | Chrome only, emulated camera; not in abstract | major | partly | Scope in abstract; Firefox run planned | Abs; 4.5 |
| R1-8 | RQs lack criteria and miss the analogue objective | major | accept | Four RQs with pass criteria | 1; 3.3 |
| R1-9 | Analogue table from vendor texts; no selection rule; own system all “+” | major | accept | Selection paragraph; K3–K4 “designed” | 2.3 |
| R1-10 | “Confirmed answer” undefined; S7 label before write | major | accept | Define committed answer; report S7 in abstract | Abs; 3.3; 4.2 |
| R1-11 | Only a naive tamper test | major | accept | Add S10b–S10d | 3.3; 4.3 |
| R1-12 | Figure defects (overlap, overflow, no legend for box plot) | minor | accept | Redraw; full captions | Figs 1–3 |
| R1-13 | Mixed reference style; missing data | minor | accept | One rule; OpenAlex fixes | Refs |
| R1-14 | Name order, decimals, “ten scenarios” | minor | accept | Copy-edit | Front; 2.5; 4.4 |
| R1-15 | Thin implications for universities | major | partly | Implications paragraph | 4.5; 5 |
| R1-16 | “Impossible” to modify existing systems | minor | accept | Design argument instead | 2.4 |
| R1-17 | T_d polled every 200 ms | major | accept | Use server receive time | 3.3; 4.1 |
| R2-1 | No threat model; key is non-extractable but usable | critical | accept | Attackers A1–A3 paragraph | 3.1; 4.3 |
| R2-2 | Deleted unsent tail events not detectable | major | partly | Limitation; checkpoints as future work | 4.3; 4.5 |
| R2-3 | Whose clock defines the deadline? | major | accept | Describe clock offset and clamping | 3.1 |
| R2-4 | IndexedDB eviction | minor | partly | Mention persist() check | 3.1 |
| R2-5 | No versions, commit, raw data | major | accept | Versions table; availability note | 3.2 |
| R2-6 | Energy cost of proctoring not measured | major | reject | Out of scope; claim reworded | 2.5 |
| R2-7 | No baseline system | minor | reject | Not like-for-like; S5 vs S1–S4 | 3.3 |
| R2-8 | Abstract too long | minor | partly | Shorten abstract, keep title | Abs |
| R2-9 | Privacy of local video not discussed | major | accept | Ethics paragraph | 4.5 |

![Figure 3. Feedback items by part of the article and severity (left) and by decision (right); n = 26](figures/fig3_comments.png){width=82%}

Methods received the most items (10 of 26), which matches the MOOSE result: the draft reports results well but not how they were obtained. All three critical items concern the link between evidence and claims.

**Partly accepted and rejected items.** *R1-5:* the shared VM is accepted as a confounder; a second VM is planned for the re-run, but identical hardware cannot be promised. *R1-7:* Firefox uses the same Playwright scripts; Safari needs macOS hardware and stays future work. *R1-15:* an implications paragraph is added, but no examiner survey — that would be a new study. *R2-2:* signed checkpoints of the chain head are a design change, so v3 states the limit instead of a fix. *R2-4:* the client already requests persistent storage before the exam (`navigator.storage.persist()` in `apps/web/src/modules/exam/preflight.ts`); v3 mentions it without an eviction experiment. *R2-8:* the abstract is shortened, the title kept. **Rejected:** *R2-6* (energy cost) belongs to a paper on the proctoring module with real low-end devices; v3 removes the untested claim instead. *R2-7* (baseline): another product changes many factors at once; scenario S5 already isolates one design decision. Both reasons go into the limitations.

## 4.3 Revised fragments for v3

The fragments are in English here; v3 will contain their Russian translation.

**(a) Refined research questions (R1-8, R1-10, R1-11).**

> **RQ1.** Under emulated faults (offline 10–120 s, server unreachable, reload, tab closure, slow network), is any *committed* answer — one whose IndexedDB transaction has completed — missing on the server after recovery? *Criterion:* none; report the 95 % upper bound of the loss rate.
>
> **RQ2.** (a) How long after the network returns do all stored answers reach the server (*T*~d~, from server receive time)? *Criterion:* median ≤ 10 s. (b) Is the “saved” label shown only after commit, and how long is the local save? *Criterion:* median ≤ 100 ms, never before commit.
>
> **RQ3.** For attackers A1–A3 (below), does the server stop at the first altered, removed or reordered event?
>
> **RQ4.** Which of the selected platforms provide K1–K5 according to their public documentation on a stated date?

The 10 s and 100 ms thresholds are those drawn in Figures 2–3 of the draft; v3 must cite their source in the project requirements.

**(b) Threat model for §3.1 (R2-1, R2-2).**

> *A1* edits stored events with developer tools but runs no code in the page: a changed value breaks the SHA-256 link, a recomputed hash breaks the HMAC, and the server stops at the first altered event. *A2* runs code in the page: the attempt key is a non-extractable `CryptoKey`, so it cannot be exported, but A2 can still have the browser sign a forged event; the chain does not detect this, and other evidence (proctoring fragments, examiner review) is needed. *A3* reorders or deletes events before sending: reordering breaks the chain, deleting the last unsent events does not. The server is trusted. The journal makes tampering *evident* for A1 and partly for A3; it does not prevent it [@schneier1999; @crosby2009].

**(c) Clock and measurement (R2-3, R1-17).** *“The client stores the difference between server and device time at the last synchronisation; the server clamps the start of an attempt begun offline to the exam window and counts an answer only if it arrives within W = 15 min after the deadline. T~d~ is the server receive time of the last event minus the time the network was restored (1 ms resolution).”* I found the offset in `apps/web/src/modules/offline/db.ts` and the clamping in `apps/api/src/modules/attempts/service.ts`; the lead author must confirm the wording against the code.

**(d) Re-analysis of what the published tables allow (R1-2, R1-3).** For *n* = 3 the median is the middle value = 3 × mean − min − max; since means are rounded to 1 ms, the derived medians are exact to ±1.5 ms.

: Table 7. Statistics recomputed from draft v2

| Quantity | Published in v2 | Recomputed | Method |
|--------------------|------------------|--------------------|--------------|
| *T*~d~ S1 / S3 / S4, ms | means 210 / 137 / 55 | medians 274 / 61 / 60 | 3·mean − min − max |
| *T*~d~ S5, ms | mean 14 772 | median 15 238 | same |
| *T*~ui~ S1 / S3 / S4 / S5, ms | means 242 / 267 / 247 / 14 901 | medians 280 / 258 / 253 / 15 429 | same |
| *T*~d~ S2 (*n* = 6) | 37–290, mean 210 | not derivable | raw data needed |
| Coverage of [min; max] for the median | — | 75 % (*n* = 3); 96.9 % (*n* = 6) | 1 − 2·0.5^*n*^ |
| Lost answers 0 of 143 | — | 95 % upper bound 2.1 % per answer | 1 − 0.05^1/143^ |
| Runs with a loss 0 of 31 | — | 95 % upper bound 9.2 % per run | 1 − 0.05^1/31^ |
| Tampering detected 3 of 3 | — | 95 % lower bound 36.8 % | 0.05^1/3^ |
| S7: last answer lost 5 of 6 | — | 95 % CI 35.9–99.6 % | Clopper–Pearson |

The per-answer bound assumes independent answers, but answers in one run share one outage, so the per-run bound (9.2 %) is the safer claim — v3 needs more runs, not more answers per run. The 3/3 tamper result is deterministic by design: more runs of the same attack add nothing, new attacks do. Without raw data I cannot compute the S2 median, an interval for *t*~save~, the pooled median of the 40 save times (to settle 15 vs 16 vs 17 ms), or any test of dependence on outage length.

![Figure 4. Proposed display of Table 3 of the draft for *T*~d~: range, published mean, and median derived from the published numbers (*n* = 3). Shaded: the 200 ms polling step of the measurement](figures/fig4_reanalysis.png){width=78%}

Figure 4 shows what the v2 table hides: in S1 and S3 the mean is far from the median, and all values lie within one polling step, so independence from outage length is plausible but not shown.

**(e) Revised abstract sentence (R1-2, R1-10).** Two options were offered:

> *Option 1:* “In 31 runs no committed answer was lost (0 of 143; 95 % upper bound 9 % per run); after reconnection the median delivery time was 60–274 ms (3–6 runs per outage length), but a reload during the save lost the last, uncommitted answer in 5 of 6 runs.”
>
> *Option 2:* “No committed answer was lost in 31 runs; delivery took at most 295 ms (2–6 runs per scenario, Chrome, one virtual machine).”

**(f) Revised limitations paragraph for §4.5.**

> All components, including the load generator, ran on one virtual machine with emulated faults, so client–server latency was near zero and the generator shared the CPU with the server (230 of the nominal 250 requests/s). Each scenario was repeated 2–6 times; we report medians and ranges, which cover the median with 75–97 % probability — not enough to compare scenarios statistically. Only Chrome was tested and the camera was emulated, so the accuracy and device cost of proctoring were not evaluated, and the load test did not upload video. Tamper tests covered direct edits (A1); code running in the page (A2) and deletion of unsent events (A3) are beyond what the chain alone detects. No other platform was used as a baseline (S5 isolates one design decision instead), and the analogue comparison is based on documentation, not tests.

**(g) Novelty and conclusion (R1-1, R1-9, R1-16).** The five novelty items stay, in two groups: *evaluated here* — (1) the browser-only local-first architecture with a server-verified hash-chained journal and (5) its experimental evaluation; *designed, evaluation planned* — (2) on-device adaptive proctoring, (3) “a network loss never raises risk”, (4) local recording of oral answers. §5 begins: *“Among the ten platforms examined through their public documentation, none combines … The experiment confirms the first part of this design — offline continuation and tamper evidence; proctoring and the oral exam are implemented but not yet evaluated.”* “Impossible” in §2.4 becomes a design argument: offline work must be built into the data model, not added to a system that assumes a permanent connection.

## 4.4 Revision summary (v2 → v3)

: Table 8. Revision summary

| Part | Draft v2 | Version v3 | Items | Status |
|-----------|--------------------|----------------------|-----------|-----------|
| Abstract | Long; “confirmed” undefined; no scope | Shorter; committed answer; S7 loss; scope stated | R1-7, R1-10, R2-8 | Text done |
| §1 | Three RQs, no criteria | Four RQs with criteria | R1-8 | Text done |
| §2.3–2.5 | No selection method; all “+”; novelty as achieved | Selection rule and date; evaluated vs designed | R1-1, R1-9, R1-16, R2-6 | Text done |
| §3.1 | No threat model or clock | A1–A3; clock; storage persistence | R2-1, R2-3, R2-4 | Text done, to confirm |
| §3.2–3.3 | One VM; no versions; 200 ms polling; naive attack | Versions; second VM; server timing; S10b–S10d; answer counts | R1-4, R1-5, R1-6, R1-11, R1-17, R2-5 | Re-run needed |
| §4.1–4.4 | min–max (mean) | Median, range, coverage, bounds | R1-2, R1-3 | Format done; new data needed |
| §4.5, §5 | Short limitations; untested claims | New limitations, implications, privacy | R1-7, R1-15, R2-2, R2-7, R2-9 | Text done |
| Figures, refs, style | Overlaps; mixed styles | Redrawn; one style | R1-12, R1-13, R1-14 | Text done |

Of the 26 items, 18 are addressed by text written for v3 (five of them partly, by decision), 6 need new runs or raw data before v3 can be final (R1-2, R1-3, R1-4, R1-5, R1-11, R1-17), and 2 were rejected with reasons.
