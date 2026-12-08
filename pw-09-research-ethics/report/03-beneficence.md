# 3. Beneficence: Maximising Benefits, Minimising Harm

## 3.1 The duty

Beneficence has two sides: "do not harm" and "maximise possible benefits and minimise possible harms" [@belmont1979]. The Belmont Report (Part C, 2. Assessment of Risks and Benefits) asks researchers to consider physical, psychological, social and economic harms, to judge both their probability and their severity, and to change the design if the risks can be reduced. APA Principle A, Beneficence and Nonmaleficence, adds that researchers "take care to do no harm" and guard against factors "that might lead to misuse of their influence" [@apa2017]. The lecture goes further: beneficence means "not just protecting people from harm, but actively striving to secure their wellbeing", and when a study gives no immediate benefit to the participants, this must be said at the outset [@iied2014].

An exam is a sensitive situation even without research. Students are stressed, and proctoring adds the feeling of being watched. Medical students in a survey worried most that their exam would be invalidated because of an unstable connection, background noise or webcam problems, and about privacy [@meulmeester2021]. These are exactly the harms the platform is designed to reduce.

## 3.2 Benefits and risks of the pilot

**Benefits.** For society: online exams that do not punish students for bad internet, and evidence on how a local-first design behaves on real networks. For participants: a free practice exam and, after the study, a short summary of the results. The direct benefit is small, so the information sheet does not promise more.

**Risks.** Table 3 lists eight risks with the author's qualitative judgement of likelihood and severity (1–5) before and after mitigation; Figure 4 shows the same scores. The highest risk is a false flag that turns into an unfair accusation: it is a social and psychological harm, and it can affect a student's record.

: Table 3. Risk–mitigation matrix for the pilot (L = likelihood, S = severity, 1–5; author's judgement)

| Risk | L×S before | Mitigation | L×S after |
X
| R1 False flag leads to an unfair accusation | 3×5 = 15 | Risk score only sorts the review queue; a human examiner decides; pilot flags have no consequences for grades; dark frames never produce "no face" | 1×3 = 3 |
| R2 Stress, feeling watched | 4×3 = 12 | Small camera preview, calm interface, hints ("sit in front of the camera") instead of accusations; practice exam, not a final one | 3×2 = 6 |
| R3 Leak of video fragments | 2×5 = 10 | Only fragments leave the device; TLS; access only for the exam's examiner; 30-day retention; encrypted disk and backups (Section 5) | 1×4 = 4 |
| R4 Face detector works worse for some groups | 3×4 = 12 | Measure false-flag rates per subgroup; per-student exceptions; human review (Section 4) | 2×2 = 4 |
| R5 Answers lost on a bad network | 2×4 = 8 | Local-first log: 0 of 143 offline answers lost in the experiment; fix the two client defects before the pilot | 1×2 = 2 |
| R6 Pressure to consent | 4×3 = 12 | Independent recruiter, equal alternative, examiner blind to participation (Section 2) | 1×3 = 3 |
| R7 Data re-used for another purpose | 2×4 = 8 | Purpose stated in consent; new use needs new consent; no model training (Section 5) | 1×3 = 3 |
| R8 Extra costs: mobile data, time | 3×2 = 6 | Video is not streamed; event log ~3.9 KB per minute; mobile data compensated | 2×1 = 2 |

![Figure 4. Qualitative risk scores of the pilot before and after mitigation (the author's judgement from Table 3)](figures/fig4_risk_matrix.png){width=78%}

Several mitigations come from the product itself. The team article recommends that "loss of connection must not raise the risk score" and that a broken hash chain should send the attempt to a human, not cancel it [@team2026article]. The server marks held-back events only when a device was online and sending, so "being offline, a closed page or a hub never looks like this" [@examrepo2026]. Mobile data matter in remote regions: in the experiment, even in the worst case for adaptive recording (the emulated camera showed no face, so the "no face" signal was always on) only 24 % of the recorded video, 3.1 of 13 MB, was uploaded, and the event log took about 3.9 KB per minute [@team2026article]. With a real face the share should be lower, but the pilot must measure it, not assume it.

## 3.3 Dilemma 2: the connection keeps dropping

*Scenario.* During the pilot a student in a village loses the connection eleven times in 40 minutes. Every time the session comes back, her camera shows a different angle because she moves the laptop closer to the window to find a signal. The examiner sees many events and asks whether to mark the attempt as suspicious.

*Analysis.* Treating the drops as suspicious would harm the student for something she cannot control — her place of living. It would break beneficence (harm without benefit) and justice (the burden falls on rural students). Moving the laptop is also a reasonable reaction to bad internet.

*Decision.* The network drops are context, not evidence. The answers were saved on the device and delivered later, so nothing was lost; the examiner looks only at fragments around the actual markers, and the student is not contacted as a suspect. For the research, the case is valuable data about real networks, and it is reported in aggregate form ("the longest series of drops was …") without identifying the village.
