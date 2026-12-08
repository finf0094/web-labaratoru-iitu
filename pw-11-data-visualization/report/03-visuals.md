# 3. Visual representations and their interpretation

## 3.1 Process diagram

![Figure 1. Research process of the diploma project: from the problem and the hypothesis to data collection, analysis and the conclusion, with a loop back when a defect is found](figures/fig01_process_flow.png){width=100%}

Figure 1 shows the steps of the study. The problem (exams break when the Internet drops) leads to a literature review and to the **hypothesis**: if every answer is first written to a local log on the device, no answer will be lost during an outage. Then the system is designed and built, and **data are collected** in an experiment with 31 runs and a load test with 1 000 simulated users. In the **analysis** step the key question is a decision: were any answers lost? If yes, the defect goes back to the build step. The experiment found two client defects — the "saved" label appeared a few milliseconds before the real write, and delivery was slow when only the server was unreachable — and small fixes were proposed for both [@zholdygaliev2026draft]. If no (0 of 143 confirmed answers lost), the study goes to the **conclusion**. The diagram makes clear that the research is iterative, not a straight line.

## 3.2 Conceptual framework

![Figure 2. Conceptual framework: independent variables (network conditions), the mechanisms of the system and the dependent variables (outcomes)](figures/fig02_conceptual_framework.png){width=100%}

Figure 2 links the variables of the study. The **independent variables** are the network state, the length of the outage and the load. They act on the **mechanisms** of the system: the local event log, the hash chain with HMAC, synchronisation with back-off and on-device proctoring. The **dependent variables** are the number of lost answers, the delivery time $T_d$, the share of detected tampering and a fair decision by a human reviewer. Device, browser and region are **moderators**: they can change the strength of the effect (for example, a slow phone in a rural school). The framework explains which numbers were measured in the experiment and why.

## 3.3 Statistical charts: box plots and a correlation heatmap

![Figure 3. Box plots: a) length of abstracts by publication type; b) citations of the 43 reviewed studies compared with the other records (log scale)](figures/fig03_boxplots.png){width=100%}

Box plots show the median, the quartiles and the outliers of a distribution. In Figure 3a the median abstract has about 200 words for journal articles (201) and conference papers (191) and fewer for book chapters (150). The journal group has many long outliers — 13 records with more than 650 words; in such records the source has probably stored a longer text (for example, the start of the paper) instead of a real abstract. This is a data-quality signal: such records must be read with care. Figure 3b shows that the 43 studies included in the PW8 review are cited about as often as the other records (median 1 citation in both groups). So the review did not pick only "famous" papers; most of the field is young and rarely cited.

![Figure 4. Spearman correlation matrix of the numeric and Boolean variables of the literature dataset (lower triangle)](figures/fig04_correlation_heatmap.png){width=72%}

The heatmap (Figure 4) has one clear relation: **year and citations** are negatively correlated (ρ = −0.56). Newer papers had less time to be cited, so citation counts cannot be used alone to judge quality in this young field. All other correlations are weak (|ρ| < 0.2). Having a Kazakhstani author is not related to citations, open access or inclusion in the review — the country effect is about *how many* papers there are, not about their kind (see Section 3.6).

## 3.4 Comparative illustrations

![Figure 5. Colour-coded comparison of ten analogues and the proposed system on five criteria (data: team article, Table 1)](figures/fig05_comparison_table.png){width=90%}

Figure 5 turns Table 1 of the team article into a colour-coded table. Green means the feature is present, yellow — partly present, red — absent or not stated. The red column K4 shows at once that **no analogue supports oral exams**, and column K2 shows that only three analogues fully continue an exam without the network. The best analogues (ExamSoft Examplify, Inspera) score 2.5 of 5; the proposed system covers all five criteria. The colours let the reader compare 55 cells in a few seconds instead of reading the table line by line.

![Figure 6. Dumbbell chart: minimum and maximum time to deliver offline answers after the connection returns, by scenario (log scale)](figures/fig06_dumbbell_delivery.png){width=95%}

Figure 6 pairs the minimum and maximum delivery time for each scenario. In all scenarios where only the client lost the network (S1–S4, S6) the answers reached the server in less than 0.3 s; after a closed tab (S8) it took about 0.55 s, and the length of the outage (10 s or 120 s) did not make delivery slower. The outlier is S5, the unreachable server: 10–19 s. This is not a slow network but the back-off timer (1–30 s with ±25 % jitter) waiting before the next try. The chart therefore separates two different causes of delay and answers RQ2: answers are kept and arrive quickly once a route to the server exists. The chart leaves out S7, which has no delivery time: there the risk is not delay but the loss of the last, still unconfirmed answer when the page is reloaded during the write (5 of 6 runs). This is the main limitation of the client found by the experiment.

## 3.5 Infographic: visual abstract and timeline

![Figure 7. Visual abstract of the project with the main results and a timeline of key developments in the field](figures/fig07_visual_abstract.png){width=100%}

Figure 7 is a one-page summary for a reader who has no time for the article. Five cards give the main numbers: 0 of 143 confirmed offline answers lost, delivery within 295 ms in scenarios S1–S4, a local save in 11–31 ms, 3 of 3 tampering attempts detected, and a load test with 1 000 users (median 44 ms, p95 746 ms). The timeline below places the project in history: the personal-data law of Kazakhstan (2013), the first invigilated online exams (2016), the move to remote exams during COVID-19 (2020), the ethics debate on proctoring [@coghlan2021], the security audit of proctoring tools [@burgess2022], the EU AI Act that classes AI in education as high-risk (2024), and this project (2026).

## 3.6 Geographic visualization

![Figure 8. World map of the literature records by the country of the authors (log colour scale); Kazakhstan is outlined](figures/fig08_map.png){width=100%}

Figure 8 shows where the research comes from. Of 513 records, 351 report an author country; together they come from 66 countries. The darkest countries are India (109 records), the USA (62) and Indonesia (31), followed by Australia, China and Malaysia. **Kazakhstan has only 6 records**, and Central Asia as a whole is almost white. This is the regional gap of RQ1: most solutions are tested where the Internet is good, while the problem of this project — remote regions with unstable connection — is typical for Kazakhstan and is barely studied there.

## 3.7 Network diagram

![Figure 9. Co-occurrence network of 14 concepts in titles and abstracts (node size = number of records, edge width = number of records with both concepts; edges with fewer than 8 shared records are hidden)](figures/fig09_concept_network.png){width=90%}

Figure 9 is a concept map of the literature, similar to the maps made by VOSviewer [@vaneck2010]. The centre is formed by **proctoring (488 records), cheating (447) and online exam (319)**, with thick links between them: proctoring and cheating appear together in 439 records. Face and gaze detection, deep learning and privacy are close to this centre. The two topics that matter most for this project are on the edge: **connectivity** (82 records) and **blockchain / hash** integrity (21 records, only 4 of them also mention connectivity). The network therefore shows visually what the PW8 review found in text: the field studies *how to catch cheating*, not *how to keep the exam alive when the network fails*.

## 3.8 Interactive visualization

![Figure 10. Screenshot of the interactive Plotly dashboard (`figures/fig10_dashboard.html`)](figures/fig10_dashboard.png){width=100%}

The dashboard (Figure 10) is a single HTML file that works offline in any browser (the Plotly library is embedded). It has four linked panels: records per year by type, delivery times per scenario, concept frequencies and citations against the number of authors. The user can hover over a point to see the title of a paper, click the legend to hide a publication type, and zoom into any period. The first panel shows the growth of the field: from 6–11 records a year before 2020 to 136 in 2025 and 136 in 2026. Interactivity is useful here because the dataset is too large to label every point in a static figure.

## 3.9 Project journey map

![Figure 11. Journey map of one exam with a network failure: actions of the student, the system and the teacher at each stage, and the student's feeling](figures/fig11_journey_map.png){width=100%}

Figure 11 follows one exam through seven stages. For each stage it shows what the student, the system and the teacher do. The bottom line shows the student's feeling. The low point is the moment when the network drops: this is the **pain point**, the fear of losing answers. The design answers it in the next stages — the student sees an "offline" badge instead of an error, continues to answer, and the answers are sent automatically after reconnection; the teacher sees "network" and not "violation". The map is used in the diploma to explain *why* each technical mechanism exists from the user's point of view.

## 3.10 Literature review map

![Figure 12. Treemap of the 43 studies included in the PW8 review, by theme and publication type (darker tile = journal article)](figures/fig12_literature_treemap.png){width=95%}

Figure 12 clusters the 43 reviewed studies into the four themes of PW8. The area of a block is the number of studies. The largest block, T1 (16 studies), *describes the problem*: connection failures as a barrier to fair exams, mostly in surveys. T2 (12 studies) makes proctoring less dependent on bandwidth but still assumes that the connection stays up, and T4 (10 studies) protects exam records, mostly with blockchain. **The smallest block is T3 — only 5 studies on letting the exam continue without the network.** So even inside a review that was searched specifically for connectivity, the problem is described much more often than it is solved. Together with the map and the network, the treemap shows the gap from a third angle, which makes the conclusion about the gap more reliable.
