# 1. The reviewed document and the review set-up

## 1.1 What was reviewed

The document under review is draft v2 of our team's journal article [@draft2026]. It is written in Russian; its title in English is *“Answer preservation in online exams under unstable internet: a local-first architecture with a hash-chained event log and its experimental evaluation”*. The authors are S. Zholdygaliev (lead author), A. Kulush (me), R. Yermukhan and S. Kamalova. The draft has five sections, three tables, three figures and 35 references.

It describes the exam system of our diploma project: every answer is first written to IndexedDB as an event, each event is hashed with the previous one (SHA-256) and signed with an HMAC key of the attempt, and the server checks the chain and stores events append-only. The draft asks three research questions (draft §1, translated):

1. Are answers lost when the connection is lost, the page is reloaded or the tab is closed?
2. How fast do the stored data reach the server, and how fast does the interface confirm an answer?
3. Does the server detect changes to data stored on the device while it was offline?

The answers come from an experiment with network emulation on one virtual machine (scenarios S1–S12, Table 2 of the draft). The headline results as reported: in “31 runs” none of 143 answers given offline was lost; after reconnection all answers reached the server within 295 ms; when only the server was unreachable, delivery took 9 945–19 133 ms; a local save took 11–31 ms; tampering in IndexedDB was detected in 3 of 3 runs at the changed event; 1 000 simulated students produced 14 958 requests (230.3 per second, median 44 ms, p95 746 ms, p99 850 ms); and two client defects were found — an early “saved” label and slow delivery when only the server is down.

## 1.2 Roles in the simulation

The assignment asks a student to review another student's work and then to revise his own work after feedback. I used one document in two roles (Figure 1):

* **Role 1 – peer reviewer (Tasks 1–2).** Most of the draft text was written by my teammates, mainly by the lead author. I wrote a structured review and a feedback letter. As a co-author I am **not independent**. The Peer Evaluation System report warns that peers tend to over-mark friends [@singh_peer]. To reduce this leniency bias I scored the draft item by item against fixed checklists and checked each number against the tables of the draft, not from memory.
* **Role 2 – co-author who revises (Tasks 3–5).** I combined my review (Reviewer 1, R1) with the comments of a second reviewer. **Reviewer 2 (R2) is simulated**: I wrote those comments for this exercise in the role of a security and systems reviewer; they are labelled everywhere. Then I sorted all comments, decided on each and wrote revised fragments for v3.

![Figure 1. The simulated review process: steps 1–4 in the reviewer role, steps 5–8 in the co-author role](figures/fig1_process.png){width=85%}

## 1.3 Review instruments

**MOOSE checklist.** The course file is the MOOSE reporting checklist for meta-analyses of observational studies [@moose_form; @stroup2000]: 34 items in six parts (background, search strategy, methods, results, discussion, conclusions). In the course template the “Reported” column is pre-filled with “Yes”, so I filled it myself. Our draft is not a meta-analysis, so I used one rule:

* items about the **experiment** (problem, hypotheses, outcomes, design, confounding, statistics, uncertainty, bias, generalisation) are applied to the draft's own experiment;
* items about **search and included studies** are applied to the literature review and the comparison of ten analogue platforms (draft §2), because that comparison is a small evidence synthesis;
* an item is marked **N/A** only when it has no meaning for this kind of article, and the reason is given.

Each item got a status *Yes / Partly / No / N/A* and a location in the draft. For the summary score, Yes = 1, Partly = 0.5, No = 0, and N/A items are excluded.

**Peer Review Guidelines.** The course guidelines [@prg] describe how to give feedback (positives first, questions instead of verdicts, patterns, priorities, resources, “one reader”). They shaped the letter in Section 3, which is checked against them in Table 5.

**Assignment criteria.** The four criteria of Task 1 (clarity of the research question, methodology, data analysis, conclusions) form the structure of Section 2.
