# 1. Introduction

## 1.1 Research topic

My diploma project is a web system for written and oral online exams that keeps working when the internet connection is lost. Every answer and every proctoring event is first saved in the browser (IndexedDB) and sealed into a SHA-256 hash chain with an HMAC; the server checks the chain and stores the events in append-only form. Proctoring (face presence, head turn, gaze, voice, browser actions) runs on the student's device with MediaPipe in a Web Worker. Only short video fragments around risk moments and random control fragments are uploaded, a network drop is never treated as a violation, and the final decision is always made by a human examiner [@team2026]. In the team's experiment no confirmed answer was lost in 31 runs (143 answers given offline), and a change of an answer inside IndexedDB was detected in 3 of 3 runs exactly at the changed event [@team2026].

Two research questions from this design are directly connected with the literature on proctoring: (1) *how reliable are the automatic signals* (face, gaze) that a proctoring system shows to an examiner, and (2) *how much can software running on the student's own computer be trusted*. A systematic review of AI-based proctoring [@nigam2021] and an ethical analysis [@coghlan2021] show that both questions are open. For this practical work I therefore chose two articles that study exactly these questions, so that the critical evaluation is useful for the diploma and not only an exercise.

## 1.2 How the articles were selected

The search was made in the arXiv repository and in the OpenAlex index with queries such as *proctoring*, *online exam monitoring* and *exam integrity*. Four inclusion rules were applied: (1) the article is about online exam proctoring or exam integrity; (2) the full text is openly available on arXiv, so that every claim in this report can be checked against the original; (3) the article reports its own empirical work (not only an essay or a review); (4) it was published in 2020 or later. Coghlan et al. [@coghlan2021] is a strong article but was excluded because it is a philosophical analysis without data, so its methodology cannot be evaluated with the same criteria. "Examining Monitoring System: Detecting Abnormal Behavior in Online Examinations" (arXiv:2402.12179) was also considered at the abstract level as an average candidate. The final choice was:

* **Article 1 (average):** Shih et al. [@shih2024], a four-page work-in-progress and demonstration paper from Duolingo about a gaze plot that helps proctors review exam videos. It was chosen as *average* because the problem is real and clearly stated, but the evidence is thin: one satisfaction survey of 11 proctors and an evaluation plan that has not yet been carried out.
* **Article 2 (good):** Burgess et al. [@burgess2022], a 19-page paper published at the USENIX Security Symposium 2022, a top peer-reviewed security venue. It was chosen as *good* because it uses several independent methods, large public datasets, clear threat models and openly released data and tools.

: Table 1. The two evaluated articles and where to find them

| | Article 1 (average) | Article 2 (good) |
|--------------------|-----------------------------|-----------------------------|
| Title | AI-assisted Gaze Detection for Proctoring Online Exams | Watching the watchers: bias and vulnerability in remote proctoring software |
| Authors | Y.-S. Shih, Z. Zhao, C. Niu, B. Iberg, J. Sharpnack, M. B. Baig (Duolingo) | B. Burgess, A. Ginsberg, E. W. Felten, S. Cohney (Princeton, Georgetown Law, Univ. of Melbourne) |
| Year, venue | 2024, HCOMP-24 Works-in-Progress and Demonstration track | 2022, 31st USENIX Security Symposium |
| arXiv link | <https://arxiv.org/abs/2409.16923> | <https://arxiv.org/abs/2205.03009> |
| PDF link | <https://arxiv.org/pdf/2409.16923> | <https://arxiv.org/pdf/2205.03009> |
| DOI | 10.48550/arXiv.2409.16923 (arXiv DOI; no publisher DOI found in OpenAlex) | 10.48550/arXiv.2205.03009 (arXiv DOI; USENIX papers have no DOI) |
| Publisher page | — | <https://www.usenix.org/conference/usenixsecurity22/presentation/burgess> |
| Length, version read | 4 pages, v1 (25 Sep 2024) | 19 pages incl. appendices, v1 (6 May 2022) |
| Citations (OpenAlex, Dec 2026) | 16 | 54 |

## 1.3 Evaluation criteria

Each article is evaluated with the seven questions of the assignment. In addition, to compare the two articles in a simple and visible way, I score each one on nine criteria from 1 (very weak) to 5 (very strong) (Table 2). The criteria follow general rules of research design — a clear question, a design that fits the question, enough and well-described data, conclusions that do not go beyond the evidence [@creswell2018rd] — and, because both articles build or examine IT artefacts, the design-science requirement that an artefact must be rigorously evaluated [@hevner2004]. All claims refer to the arXiv versions; section, table and page numbers are given so they can be checked.

: Table 2. Criteria used to evaluate and score the articles

| Criterion | What I check | Score 5 means | Score 1 means |
|--------------------|--------------------------------------|---------------------|---------------------|
| Clarity and rationale | Is the problem clear and well motivated? | Clear question, motivated with literature | Vague goal |
| Research design and sampling | Does the design answer the question? Is the sample large and well described? | Several methods, large described samples | No real data |
| Data analysis | Are suitable techniques used? Uncertainty reported? | Proper statistics, error bars, tests | Only raw means or none |
| Conclusions match evidence | Do the conclusions follow from the results? | Every claim supported | Claims not tested |
| Credibility and reliability | Can the results be trusted and repeated? | Replicable, cross-checked | Single unverified source |
| Transparency | Are data, code, models, settings disclosed? | Released openly | Key details hidden |
| Generalizability | Do results apply beyond the studied case? | Shown on several settings | One narrow case |
| Relevance to our platform | Can the diploma project use the results? | Changes our design | Not applicable |
| Structure and presentation | Organization, figures, tables, references | Clear and error-free | Hard to follow |
