# 3. Article 2 (good): Watching the watchers — bias and vulnerability in remote proctoring software

## 3.1 Bibliographic data, link and screenshots

: Table 5. Bibliographic data of Article 2

| Field | Value |
|--------------------|------------------------------------------------------------|
| Full reference | Burgess B., Ginsberg A., Felten E. W., Cohney S. *Watching the watchers: bias and vulnerability in remote proctoring software.* 31st USENIX Security Symposium (USENIX Security 22), 2022; arXiv:2205.03009 [cs.CR] [@burgess2022] |
| Link | <https://arxiv.org/abs/2205.03009> (PDF: <https://arxiv.org/pdf/2205.03009>; USENIX page: <https://www.usenix.org/conference/usenixsecurity22/presentation/burgess>) |
| Type and venue | Full peer-reviewed research paper, USENIX Security Symposium |
| Affiliation | Princeton University, Georgetown Law, University of Melbourne (computer security + law) |
| Length | 15 pages + 4 pages of appendices, 4 tables and 2 figures in the main text, 39 references |
| Released artefacts | Survey data (github.com/WWP22/ProctoringSuiteAdoption), analysis tool (…/ProctoringSuiteAnalysisTool), image selections and classifier code (…/AIVerify) |

![Figure 4. Screenshot of the arXiv abstract page of Article 2 (https://arxiv.org/abs/2205.03009, taken 8 December 2026)](figures/fig_a2_abs.png){width=72%}

![Figure 5. First page of the Article 2 PDF (arXiv:2205.03009v1)](figures/fig_a2_page1.png){width=46%}

## 3.2 Summary

The authors ask whether remote proctoring software used for U.S. law school exams and bar (lawyer licensing) exams really protects exam integrity, whether it is fair, and what it costs students in security and privacy. They (1) surveyed the top 180 law schools and all state bar associations and found that four suites — Examplify, ILG Exam360, Exam4 and Electronic Blue Book — are used by 93 % of law schools and 100 % of remote bar exams (section 3.3, Table 1); (2) reverse engineered these four suites against three realistic adversaries — a law student, a law student with a computer-science background, and an experienced reverse engineer (sections 4.1–4.4); (3) built and released a semi-automatic analysis tool (section 4.5); and (4) tested the face-recognition library used by Examplify (face-api.js) against four state-of-the-art classifiers on four public face datasets, overall and by race (section 5). The main findings are that all anti-cheating measures could be bypassed (for example, virtual-machine detection by checking the CPU vendor string, or a browser recompiled to report the process name "explorer.exe"), that one suite keeps a privileged service running after the exam, and that all face classifiers have high error rates that differ between racial groups. Face-api.js had an average false non-match rate (FNMR) of 11.47 % (section 5.3). The authors recommend assessments that reduce the benefit of cheating, an opt-out from monitoring on personal hardware, and human rather than automated identity verification.

## 3.3 Methodology evaluation

**Research design.** The study is a *multi-method technical case study*: a census-style adoption survey, security analysis (static and dynamic reverse engineering, network interposition tests of TLS, see section 4.1), and a quantitative benchmark of classifiers. Each part answers one of the three stated questions (security guarantees, privacy cost, fairness), so the design fits the questions well. The threat model with three adversaries (section 4.2) makes the security claims concrete, and attacks were "validated … in a simulated test environment" (section 4.4.1), so they are not only theoretical.

**Sampling.** The product sample is not random but justified: by limiting the scope to one regulated profession, the authors could cover practically the whole market (Table 1 lists 99 schools using Examplify, 52 Exam4, 13 Electronic Blue Book; two schools did not respond and one had closed). For the face benchmark, the samples are large and described in Appendices D–E: for example, the FNMR sets contain about 13 000 subjects and 42 000 comparisons for MORPH-II and 9 100 subjects and 457 000 comparisons for VGGFace2. A weakness is that these datasets are mugshots, studio photos and web images, not webcam frames from real exams; the authors say they "accurately reflect" exam images but do not show this.

**Data-collection instruments.** Standard and named tools: disassembly and debugging, network interception, the authors' tool based on radare2 and Ghidra, five named classifiers and the FNMR/FMR metrics used by NIST's Face Recognition Vendor Test (section 5.1). The decision threshold of each classifier is not reported (the text only says a face is verified "if below a certain threshold"), which matters because FNMR and FMR depend on it.

**Procedure.** The procedure is described step by step: how reference and comparison images were selected (earliest capture as reference, up to 50 later images), which subsets test head rotation, lighting and expression (Appendix E), and how races were grouped (footnote to Table 2). Ethics are addressed openly: IRB exemption, consultation with an independent ethicist about MORPH-II images of people who did not consent, responsible disclosure to vendors, and a decision not to test server-side components.

## 3.4 Data analysis evaluation

**Techniques and presentation.** The security analysis is qualitative and is summarised clearly in feature tables (Appendices A–C). The classifier analysis uses error rates per dataset (Table 3), per head rotation (Figure 2, Appendix F.2), per lighting and session gap (Appendices F.3–F.4) and per race (Table 4, shown in Figure 6). The tables are complete and easy to check: for example, face-api.js has FNMR 0.66 %, 9.2 %, 22 % and 14 % on the four datasets, whose average is exactly the 11.47 % stated in section 5.3.

![Figure 6. Key table discussed: FNMR by race for five classifiers (Table 4 of Article 2, page 12 of arXiv:2205.03009v1)](figures/fig_a2_key_table4.png){width=85%}

**Interpretation.** Most interpretations are careful and match the numbers. The trade-off between errors is explained well: classifiers with low FNMR have very high FMR (for example VGG-Face: FNMR 1.9–4.1 % but FMR 42–83 %, Table 3), which supports the conclusion that a low-error setting for honest students would let imposters through ("security theatre"). The rotation analysis shows that face-api.js keeps FNMR below 10 % up to ±60°, while FaceNet and ArcFace already fail 69–85 % of subjects at ±60° (Appendix F.2). Here the text is slightly inaccurate: section 5.1.2 says the state-of-the-art classifiers *all* fail the majority at 60°, but in Appendix F.2 VGG-Face stays below 50 % at every angle, as the appendix itself notes.

**Potential bias and weaknesses.** (1) The word "significant" is used many times (for example "significantly higher FNMRs for subjects labelled as 'Black' versus 'White'", section 5.2), but no statistical test, confidence interval or subgroup size is reported, so some small differences in Table 4 (for example 15 % vs 15 % for FaceNet on LFWA+) cannot be called significant. (2) Thresholds are not given, so classifiers are compared at different, unknown operating points; curves of FNMR at a fixed FMR, as in the NIST practice the authors cite, would be fairer. (3) Race is used as a proxy for skin tone, which the authors themselves list as a limitation. (4) The results for face-api.js are not consistent across datasets: on MORPH-II it has the *lowest* FNMR for every group (0.0–1.1 %), on LFWA+ and VGGFace2 among the highest (11–23 %). The authors note this variance but cannot explain it. (5) The authors' strong normative position (they argue against automated proctoring) is visible, but it is clearly separated into the discussion section.

## 3.5 Conclusions evaluation

**Alignment with objectives.** The three questions from section 4.1 are each answered: security guarantees are not met (section 4.4.1), the privacy cost is high and consent is not meaningful (section 4.4.2), and fairness is not ensured (section 5). The recommendations in section 6 follow from these findings. One statement goes beyond the data: the introduction says the authors have no "reason to suspect" different results in other examination settings, but this is not tested.

**Contribution to the field.** The paper is described by the authors as the first systematic technical analysis of the proctoring ecosystem of a whole profession. It contributes evidence (not anecdotes) for concerns raised in media and in ethics papers, three reusable public artefacts, and a clear argument that software on student-controlled hardware cannot guarantee integrity (section 6, "Fundamental Challenges of Remote Examination").

**Limitations and future research.** Stated limitations: one profession, client side only, no Mac versions analysed, race instead of skin tone. Not stated: the time gap (software versions change quickly), the lack of real exam images and real flag rates, and the missing statistical testing. Future research would naturally include a study with webcam images from real exam conditions and a check of whether vendors fixed the disclosed problems.

## 3.6 Critical questions

* **Clarity and rationale.** Very clear: three concerns (integrity, fairness, privacy) are named in the abstract and used to structure the paper; the high stakes of law licensing justify the case. Score 4.
* **Relevance of methods.** Reverse engineering is the only way to verify closed-source security claims; public face datasets are a reasonable substitute for real exam images, which cannot ethically be collected at this scale.
* **Credibility and reliability.** High: attacks were validated, the analysis tool was checked against the manual analysis (one false positive found and explained, section 4.5.2), numbers in the text match the tables, and the venue is peer-reviewed.
* **Transparency.** Very high: data, tool and code are released; ethics, disclosure and scope decisions are explained. Minor gaps: thresholds and subgroup sizes.
* **Generalizability.** The security findings (client-side checks are bypassable) generalise well because they come from the structure of the problem; the face-error numbers depend on datasets and thresholds and should not be taken as rates in real exams.

## 3.7 Application to the field and to our platform

**Practical implications.** This article directly supports several design decisions of our platform and challenges one of them.

* *Supported:* our client is a normal web page, not a privileged system service, so it cannot keep monitoring after the exam — the risk the article found in Examplify. Our platform does not block or verdict automatically: risk only sorts the review queue and the examiner decides, which is the article's main recommendation for identity checks. A network drop is never a violation, which avoids unfair flags of the same kind as false non-matches.
* *Challenged:* the article shows that "the student has full administrative access and will always be able to bypass security features" (section 6). This also applies to our on-device proctoring: the hash chain with HMAC detects later changes to the log (3 of 3 tampering runs were detected [@team2026]), but it cannot prove that the browser produced honest signals in the first place, because the attempt key is held inside the student's browser. Therefore our server-selected random control fragments and the independent server-side re-check are not optional extras but the main integrity mechanism, and this limitation should be written honestly in the diploma.
* *Action:* our server worker plans a "same person" check on fragments. Following Table 4, its false non-match rate must be measured per group and under head rotation and poor lighting before use, and a mismatch must only create a mark for the examiner.

**Theoretical contribution.** The article connects security engineering with procedural fairness: an inaccurate classifier is not only a technical defect but an "invisible barrier" for under-represented groups (section 6). It also frames informed consent as impossible when there is no real alternative.

**Comparison with existing literature.** The fairness results agree with Yoder-Himes et al. [@yoderhimes2022], who reported racial, skin-tone and sex disparities in automated proctoring software. The privacy findings complement the student survey by Balash et al. [@balash2021], which the article cites to explain why students rarely object. The ethical concerns of Coghlan et al. [@coghlan2021] are here supported by technical evidence. Compared with the AI proctoring systems in the review by Nigam et al. [@nigam2021], which mostly report detection accuracy of their own models, this article evaluates deployed commercial systems from the outside.

## 3.8 Structure and presentation

The paper follows the usual structure of a security paper (introduction with contributions, ethics and limitations, related work, preliminaries, analysis, fairness, discussion, appendices). Feature tables in the appendices allow a fast comparison of the four suites. Some presentation errors exist: the caption of Table 4 repeats the wording of Table 3 ("FNMR averages across various datasets") without saying that results are split by race; "Ghirda" is misspelled; the tool built on radare2 and Ghidra cites reference [8], which is a thesis about the *angr* framework; and the contribution list says the survey dataset will be released "upon publication" although a link is already given. The reference list (39 items) mixes peer-reviewed sources with news articles and a tweet; this is acceptable for documenting public concern, but such sources are weaker evidence.

## 3.9 Reflection

**Strengths:** several independent methods that support each other; realistic threat model; large, described samples; open data and tools; careful ethics and responsible disclosure; practical recommendations.
**Weaknesses:** no statistical testing or confidence intervals despite frequent use of "significant"; unknown thresholds; face datasets that are not exam images; one profession and one country; some citation and caption errors.
**Suggestions:** report FNMR at a fixed FMR with confidence intervals and subgroup sizes; add a test with webcam images recorded in exam-like conditions; use a skin-tone scale instead of race labels; repeat the security analysis on later versions to see whether disclosed problems were fixed.
**Personal interpretation.** I consider this a *good* article: its conclusions rest on evidence that I could check line by line, and its weaknesses are mostly in the statistics, not in the logic. For my diploma it is the most important source of the two, because it explains *why* we should not trust the student's device and should keep a human in the decision.
