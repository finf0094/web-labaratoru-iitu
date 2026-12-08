
## 3.3 Strength of the evidence

The evidence is uneven (Figure 3). Theme T1 rests almost entirely on surveys and qualitative data, which describe experiences well but measure nothing about systems. In themes T2–T4, 10 of 27 studies report no evaluation at all, 8 report only functional tests or pilots (for example 4 participants [@davis2025]), and 7 report controlled experiments or simulations, mostly on synthetic data. Accuracy figures, where given, come from the authors' own small test sets. Taking the number of studies, their design and the consistency of findings into account, the certainty is *moderate* for T1 and *low* for T2, T3 and T4.

![](figures/fig3_evidence_heatmap.png){width=100%}

::: {custom-style="Author"}
**Figure 3.** Included studies by theme and strength of evaluation
:::

*Note: compiled by the author; cells show the number of studies.*

## 3.4 Thematic synthesis

**T1. Connectivity as a barrier to fair exams (16 studies; RQ1).** Studies from Australia, Pakistan, India, Sri Lanka, Malaysia, Fiji, Ghana, South Africa, the Netherlands and Indonesia report the same problem. In an Australian trial only 29 of 125 students who first chose an online invigilated exam continued after a practice exam, mainly because of technical difficulties and unreliable connectivity [@james2016]. In a Pakistani medical school 57% of students (470) reported connectivity issues during remote exams [@ali2025], and in another pilot 80% of the class could not launch the lockdown browser [@fatima2021]. Teachers name network connectivity among the six main challenges of online exams [@yasmin2024], and the problem is sharper for rural and regional students [@tandel2025; @chand2024; @ntshingila2025] and in low-resource settings [@felsinger2023; @eshun2025]. For students the main fear is that their exam will be invalidated because of an unstable connection [@meulmeester2021]. Proctoring adds to the load: a first video-proctored test at a Malaysian university, with the camera on and the screen shared, met issues mainly due to internet connectivity, technical and device problems [@azzman2021], and institutions using a commercial proctoring service still faced connectivity problems [@azzahro2025]. Two reviews confirm infrastructure and offline monitoring as unsolved challenges [@alhoqani2025; @harerimana2026]. The studies describe the problem but almost none proposes a technical solution: they recommend better infrastructure, training and support.

**T2. Proctoring that depends less on the network (12 studies; RQ2).** Design studies reduce bandwidth in three ways. (a) *Analysis on the device:* video is analysed locally and only results or snapshots are sent — periodic images with on-device AI instead of streaming [@rajesh2025], randomised snapshots with local voice-activity detection [@baiasy2026], edge processing on the desktop motivated by the 1.5–3 Mbit/s that continuous video needs [@maheshkumar2026], or a fully local deployment with MediaPipe face mesh evaluated in 50 sessions [@manjula2025]. (b) *No video at all:* browser events, keystrokes and application logs are analysed instead of the camera [@alnasser2026; @pane2026; @muzaffar2024; @rajas2026]. (c) *Light clients:* virtual sandboxes [@natawiguna2016], a mobile app with sensors [@setiaji2020] and a lightweight web app for resource-constrained centres [@yusuf2026]. These systems use less bandwidth, but they still expect the network to be available while the exam runs: none describes what happens to answers and evidence when the connection is lost.

**T3. Exam continuity without the network (5 studies; RQ2).** Only two studies let an exam continue without the network. The SOCAM model proposes continuous authentication and monitoring that works offline for students with limited internet, but it is not evaluated [@keyamo2024]. A conformance architecture runs the exam from a sealed exam package on the candidate's device, produces a tamper-evident execution transcript and uploads it when connectivity is restored; it is a specification without an implementation [@mammadov2026]. Other systems only detect or tolerate disconnections: a WebSocket monitoring server detects disconnections automatically [@nugroho2025], and a web exam system saved all answers of 4 pilot users but its screen monitoring degraded with bandwidth [@davis2025]. One mobile proctoring app even treats network disconnects as a cheating signal [@yaghi2022] — the opposite of a fair approach for students with unstable connections.

**T4. Tamper-evident exam records (10 studies; RQ3).** Two mechanisms are proposed. Most studies store logs or proctoring evidence on a blockchain: public or private Ethereum with smart contracts [@patil2025; @chandravathi2025; @evoh2026], several ledgers with zero-knowledge proofs [@swetha2025], blockchain with IPFS file storage [@shiva2026], blockchain-backed audit logs [@mishra2026] or a blockchain process model for exam records [@meyliana2020]. A simpler alternative keeps hashed logs: a log-lifecycle system for English proficiency tests stores logs with SHA-256 and MD5 hashes to preserve the chain of custody [@elza2025], and an in-person proctoring system aims at verifiable activity records [@tamayo2026]. The strongest evidence comes from Kazakhstan: in an experiment with 160 exam sessions, blockchain-based evidence management raised auditability from 83.8% to 96.3% and cut audit time by 37% [@sakhipov2026]. In all these studies the records are created on a connected server or ledger; none addresses records created on a disconnected device, where the problem of trust is hardest.

Table 4 summarises the themes and answers to the research questions.

: Table 4. Summary of the thematic synthesis

| Theme | Studies | Main finding | Certainty |
|-------------------|-------|-----------------------------------------|---------|
| T1 Connectivity as a barrier (RQ1) | 16 | Connection failures are a frequent, cross-country cause of disrupted and unfair exams; up to 57% of examinees affected | Moderate |
| T2 Less network-dependent proctoring (RQ2) | 12 | On-device analysis, snapshots and non-video signals cut bandwidth but assume the connection stays up | Low |
| T3 Exam continuity without network (RQ2) | 5 | Only 2 designs continue offline; neither is implemented and evaluated | Low |
| T4 Tamper-evident records (RQ3) | 10 | Blockchain ledgers and hashed logs make server-side records auditable; offline-created records are not addressed | Low |

*Note: compiled by the author.*

## 3.5 Relationships between themes and research gaps (RQ4)

The themes form a chain: T1 shows that the network fails, T2 reduces how much the exam needs it, T3 lets the exam survive its loss, and T4 makes the records collected under these conditions trustworthy. A system for students with unstable internet needs all four links. Figure 4 maps every design study to four capabilities: low network use for proctoring, continuation of the exam without the network, tamper-evident records and evaluation under network faults. Each study covers at most two capabilities; only the conformance architecture [@mammadov2026] combines offline continuation with tamper-evident records, and no study evaluates its system under emulated or real network failures.

![](figures/fig4_capability_matrix.png){width=92%}

::: {custom-style="Author"}
**Figure 4.** Capabilities of the design studies (T2–T4) compared with the diploma project
:::

*Note: compiled by the author; a filled marker means the capability is described in the study.*

: Table 5. Research gaps and their implications for the diploma system

| Gap | Evidence | Implication for the design |
|-------------------------|---------------------------|-------------------------------------|
| G1. No system combines offline continuation, on-device proctoring and a verifiable log | Figure 4 | Save every answer and event locally first and seal it into a hash chain verified by the server |
| G2. No evaluation under network failures | Figure 3, T2–T4 | Test with emulated drops, unavailable server, slow network, reloads and tampering; report data loss and delivery time |
| G3. Disconnections are sometimes treated as cheating | @yaghi2022; @meulmeester2021 | Log network events but never raise the risk score for them |
| G4. Records created offline are not protected | T4 studies | Bind each event to the previous one by hash and authenticate it with a per-attempt key |
| G5. Blockchain is chosen without comparison with simpler logs | T4 studies | Prefer an append-only hash-chained log in PostgreSQL unless several distrustful parties must verify it |
| G6. Little evidence from Kazakhstan and none on oral exams | Table 3 | Pilot in remote regions of Kazakhstan; include oral exams with local recording |

*Note: compiled by the author.*

## 3.6 Discussion

**Interpretation.** The review supports the hypothesis. Empirical studies agree that connectivity is a main obstacle to fair online exams, in line with earlier reviews that list infrastructure among the challenges of proctoring [@nigam2021; @alhoqani2025]. Technical work, however, has developed in separate directions — lighter proctoring, offline delivery and auditable records — that rarely meet. The local-first principle [@kleppmann2019] is almost absent from exam systems: the two offline designs are a model and a specification. The tamper-evident logs proposed for exams use the same idea as secure audit logs [@schneier1999] but are applied on the server, not on the student's device, where a log must be produced while offline. Combining these directions is the contribution of the diploma system, and the team's first experiment with network emulation (31 runs, 143 answers given offline, none lost, tampering detected in all three attempts) addresses gap G2 directly [@zholdygaliev2026draft]. The fairness argument is equally important: automated flags are unreliable and biased [@coghlan2021; @yoderhimes2022], so treating a dropped connection as misconduct would punish students for their location.

**Limitations of the evidence.** Most design studies are small prototypes from conferences and open repositories, evaluated by their own authors on small or synthetic data; many abstracts do not report an evaluation. Surveys rely on self-reports. No study measured data loss under controlled network conditions, so no quantitative synthesis was possible.

**Limitations of the review.** Only two open sources were searched; Scopus, Web of Science, IEEE Xplore and the ACM Digital Library were not accessible, so relevant studies indexed only there may be missing, although OpenAlex covers most of their content. Screening and coding were done by one reviewer on titles, abstracts and metadata, not full texts; the first screening stage used keyword rules, which can miss studies that describe the topic in other words. Only English abstracts were considered. To reduce these risks, all queries, rules, decisions and codes are published and can be re-run or re-assessed.

**Implications.** For *practice*, universities that run proctored exams for students in regions with weak internet should choose systems that keep answers on the device during a drop and should not count disconnections as violations. For *system design*, the four requirements in Table 5 (local-first answers, on-device proctoring, a verifiable hash-chained log, neutral treatment of disconnections) form a minimum. For *research*, systems should be evaluated under controlled network faults with reported data loss, delivery times and detection of tampering, and then piloted on real networks.

