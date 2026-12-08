# 2. Article 1 (average): AI-assisted gaze detection for proctoring online exams

## 2.1 Bibliographic data, link and screenshots

: Table 3. Bibliographic data of Article 1

| Field | Value |
|--------------------|------------------------------------------------------------|
| Full reference | Shih Y.-S., Zhao Z., Niu C., Iberg B., Sharpnack J., Baig M. B. *AI-assisted Gaze Detection for Proctoring Online Exams.* arXiv:2409.16923 [cs.AI], 2024 [@shih2024] |
| Link | <https://arxiv.org/abs/2409.16923> (PDF: <https://arxiv.org/pdf/2409.16923>) |
| Type and venue | Work-in-progress / demonstration paper, accepted to HCOMP-24 (AAAI Conference on Human Computation and Crowdsourcing) Works-in-Progress and Demonstration track |
| Affiliation | Duolingo, Inc. (five authors) and a Duolingo contractor |
| Length | 4 pages, 4 figures, 0 tables, 8 references |

![Figure 1. Screenshot of the arXiv abstract page of Article 1 (https://arxiv.org/abs/2409.16923, taken 8 December 2026)](figures/fig_a1_abs.png){width=72%}

![Figure 2. First page of the Article 1 PDF (arXiv:2409.16923v1), with the user interface of the gaze system (Figure 1 of the article)](figures/fig_a1_page1.png){width=46%}

## 2.2 Summary

The article is set in the Duolingo English Test (DET), a high-stakes online test where the webcam video and the screen are recorded and proctors review each session later (asynchronous proctoring). Looking away from the screen may mean that the test taker reads outside material, but watching a whole video to find such moments is tedious, and proctors may judge the same behaviour differently [@belzak2024]. The authors propose a tool: a gaze model is run on every video frame, each frame's predicted gaze direction becomes a point on a 2-D scatter plot, and when the proctor selects a region of the plot, all moments with a similar gaze direction are highlighted on the video timeline (article Figures 1–3). They then propose an evaluation framework based on human–ML complementarity [@rastogi2023]: the hybrid system (proctor + gaze plot) should be better than both a proctor alone and a threshold-based ML system alone. Finally, 11 DET proctors tried the tool on 300 sampled test sessions and answered five 1–5 agreement questions; all averages were between 3.73 and 4.64 (article Figure 4).

## 2.3 Methodology evaluation

**Research design.** The paper is a design-and-demonstration study: it describes an artefact and a *planned* evaluation. The planned design is strong — a three-way comparison of human-only (π~H~), ML-only (π~M~) and hybrid (π~H+M~) systems, judged end-to-end so that automation bias is included (section "Evaluation Framework"). However, the authors write that "conducting this experiment is the next step in this project", so the only executed study is a post-use opinion survey. A survey of perceived comfort cannot show that the tool makes proctoring faster or more accurate; in design-science terms the artefact is built but not yet rigorously evaluated [@hevner2004].

**Sampling.** Eleven proctors and 300 test sessions are reported (section "User Study"). It is not stated how the sessions were sampled (random, flagged, stratified by country or device), how many sessions each proctor reviewed, how experienced the proctors were, or whether participation was voluntary. All participants work for the organisation that built the tool. Eleven respondents is small for any quantitative conclusion, although acceptable for early formative feedback.

**Data-collection instruments.** The gaze model itself — its architecture, training data, accuracy and the frame rate used — is not named or described; the text only says that "a suitable frame rate would need to be selected". The survey has five self-written Likert items (article Figure 4). It is not a validated instrument such as the System Usability Scale [@brooke1996]; the footnote says that some questions "related to the details of the internal proctoring process are omitted" and that Q4 was reversed for display.

**Procedure.** The procedure is described in two sentences: proctors used the tool on 300 sessions, the results were not used for certification, and feedback was collected. There is no task description, no time measurement, no comparison condition and no information about training (Q3 suggests that documentation and videos were given).

## 2.4 Data analysis evaluation

**Techniques and presentation.** The only analysis is the mean of each survey item, shown as a bar chart (Figure 3 below; Table 4). No standard deviation, median, distribution, number of responses per item or confidence interval is given. The means are consistent with 11 answers per item (for example 4.09 ≈ 45/11 and 3.73 ≈ 41/11), but with *n* = 11 the uncertainty of each mean is large: a single proctor answering 1 instead of 5 changes a mean by 0.36.

![Figure 3. Key figure discussed: survey results of Article 1 (Figure 4 of the article, page 3 of arXiv:2409.16923v1)](figures/fig_a1_key_fig4.png){width=55%}

: Table 4. Survey results reported in Article 1 (mean of a 1–5 scale, 11 proctors)

| Item | Statement (shortened) | Mean |
|------|------------------------------------------------------------|------|
| Q1 | I felt comfortable utilizing the tool | 4.09 |
| Q2 | I felt confident that the tool was providing me with correct information | 3.73 |
| Q3 | Documentation/videos allowed me to easily understand how to use the tool | 4.64 |
| Q4 | I didn't have difficulty interpreting visual elements (reversed) | 4.36 |
| Q5 | It was easy to incorporate the tool in my normal proctoring processes | 4.18 |

**Interpretation.** The authors interpret the results only as "positive responses". This is fair as a description, but the most informative number is not discussed: the lowest score is Q2 (3.73), the proctors' confidence that the tool gives *correct* information. This is exactly the property that the article does not measure, because the accuracy of the gaze model is never reported.

**Potential bias.** (1) *Social desirability and conflict of interest:* employees rate a tool built by colleagues, and the authors evaluate their own product; there is no conflict-of-interest statement. (2) *Selection bias:* the survey covers only people who used the tool. (3) *Reporting bias:* some questions were omitted, so we do not know whether the omitted items were less positive. (4) *Reference-label bias in the planned study:* the reference labels a\* are produced only from intervals that at least one system marked as positive, so recall is "upper-bounded" — a limitation the authors honestly state.

## 2.5 Conclusions evaluation

**Alignment with objectives.** The abstract says the user study aims "to demonstrate the effectiveness of the system", and the conclusion says that the system "enables proctors to work effectively". The collected data show acceptance, not effectiveness: no time saving, no detection rate and no agreement between proctors were measured. The conclusion therefore goes further than the evidence.

**Contribution to the field.** The contribution is mainly (1) a simple, transferable interface idea — use a model's output as a *navigation aid* for a human reviewer instead of an automatic verdict — and (2) a clear, formal plan for testing human–ML complementarity in proctoring. Both are useful.

**Limitations and future research.** The limitations section is honest and specific: the plot shows gaze *direction*, not the point on the screen; an ML-only system will be weak without camera–screen calibration; the system works only for recorded (asynchronous) exams; and labels based on proctor decisions are limited. The proposed future work (the three-system experiment and a calibrated controlled study) is exactly what is missing. Missing from the list are the small sample, the lack of a model description and fairness across test-taker groups.

## 2.6 Critical questions

* **Clarity and rationale.** Clear: the problem (long videos, inconsistent proctors) is concrete and supported by a cited study [@belzak2024]. Score 4.
* **Relevance of methods.** The *planned* methods are relevant; the *executed* method (satisfaction survey) does not match the claim of effectiveness.
* **Credibility and reliability.** Low: one small internal survey, no model accuracy, no repeated measurement. The results cannot be repeated by others because the data, model and code are not available.
* **Transparency.** Partial: the interface and the evaluation formula are described well, but the model, the sampling and some survey items are hidden.
* **Generalizability.** Limited to one test (DET), one organisation, one type of proctoring (asynchronous) and trained in-house proctors.

## 2.7 Application to the field and to our platform

**Practical implications.** The idea fits our platform well. Our examiner already sees a review timeline with marks, and the on-device detectors already compute head rotation and iris points with MediaPipe Face Landmarker. Because our gaze signals are stored as events in the hash-chained log, a gaze plot could be drawn from event metadata even when only risk and control fragments of the video were uploaded. Two lessons must be taken over as well: gaze direction without calibration is not "looking at the screen", so it should never raise risk on its own; and our tool should be evaluated with the article's three-way design (examiner alone, signals alone, examiner with signals), not only by asking examiners whether they like it.

**Theoretical contribution.** The article moves proctoring research from "how accurate is the detector" to "does the human + AI team decide better than either alone" [@rastogi2023]. This matches the principle of our project that the AI only sorts and highlights, and the examiner decides.

**Comparison with existing literature.** Most AI proctoring systems in the review by Nigam et al. [@nigam2021] report detector accuracy in laboratory conditions; Shih et al. do the opposite — they report no accuracy but focus on the human reviewer, which is closer to the ethical recommendation to keep humans responsible for decisions [@coghlan2021]. Belzak et al. [@belzak2024] showed variability between proctors on the same test; the gaze plot is a possible answer to that problem, but its effect on variability is still not measured.

## 2.8 Structure and presentation

The paper follows a clear order (introduction, system overview, evaluation framework, user study, limitations, conclusion), as announced at the end of the introduction. Figures 1–3 explain the interface well. Weaknesses: there is no results table and no error bars in Figure 4; the omitted questions are mentioned only in a footnote; the "Conclusion" section contains a demo plan rather than conclusions; the reference list (8 items) is short but relevant and correctly formatted. For a four-page demo track paper the presentation is acceptable.

## 2.9 Reflection

**Strengths:** a real, well-motivated problem from a large high-stakes test; a simple interface idea that keeps the human in control; a formal and rigorous evaluation plan; honest limitations.
**Weaknesses:** the gaze model is a black box; the only evidence is a five-item survey of 11 colleagues without dispersion; effectiveness is claimed but not measured; no data, code or ethics statement.
**Suggestions:** report the gaze model and its accuracy on labelled frames; run the planned π~H~ / π~M~ / π~H+M~ comparison with review time, precision and recall; measure inter-proctor agreement with and without the plot; use a validated usability scale and report medians and spread; include an independent (non-Duolingo) reviewer group.
**Personal interpretation.** I consider this an *average* article: not wrong, but it is a promising idea plus a plan rather than a tested result. It also made me look critically at our own team article, which honestly says that the camera was emulated and proctoring accuracy was not evaluated [@team2026] — the same gap. Reading this paper showed me that a usability survey would not close that gap; we need a measured comparison.
