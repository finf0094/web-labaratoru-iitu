# 1. Foundations of Research Ethics

## 1.1 Why ethics matters

Research ethics is the set of principles that tells researchers how to treat the people who take part in their studies and how to produce knowledge that others can trust. It exists because history showed what happens without it. Doctors in Nazi concentration camps experimented on prisoners, and in the Tuskegee syphilis study (1932–1972) poor Black men in the USA were left without treatment so that the disease could be observed; the Belmont Report names both cases when it explains why research needs ethical rules [@belmont1979]. Today the harm is often less visible but still real. In 2014 a social network changed the news feeds of 689 003 users to test whether emotions spread online; the users had only accepted the general terms of service, and the study started a wide debate about consent in online research [@kramer2014].

Ethics protects three things:

* **Rights** — the right of a person to decide what happens to them and to their data;
* **Dignity** — a participant is a person, not a "data source", and must not be humiliated, deceived or treated as a suspect without reason;
* **Well-being** — research must not leave a participant worse off: physically, psychologically, socially or economically.

Ethics also protects science itself. If people stop trusting researchers, they refuse to take part, and if results are manipulated, other people build on false knowledge. The course lecture stresses that research must be "rigorous and reliable" and transparent about its methods and limitations [@iied2014].

## 1.2 The core principles

Most modern guidelines go back to the three principles of the Belmont Report (Part B "Basic Ethical Principles"): **respect for persons**, **beneficence** and **justice** [@belmont1979]. The APA Ethics Code adds five General Principles — A: Beneficence and Nonmaleficence, B: Fidelity and Responsibility, C: Integrity, D: Justice, E: Respect for People's Rights and Dignity [@apa2017]. Together with privacy and honesty, which the assignment lists separately, they give six principles (Table 1).

: Table 1. Core principles of research ethics with real-world and own-project examples

| Principle | Core idea | Real-world example | Example in the author's research |
|--------------|----------------------|--------------------------------|--------------------------------|
| Respect for persons / informed consent | People decide for themselves after receiving clear information; those with limited autonomy get extra protection | The emotional-contagion study relied on general terms of service instead of specific consent [@kramer2014] | A student must know that the camera records, what is uploaded and when it is deleted, and may refuse without penalty |
| Beneficence | Do no harm; maximise benefits and minimise risks | Medical students feared that unstable internet or webcam problems would invalidate their exam [@meulmeester2021] | A network drop is never treated as a violation; hints instead of accusations |
| Justice | Fair distribution of burdens and benefits | Tuskegee: the burden fell on poor Black men [@belmont1979] | Remote-region students carry the pilot's burden, so they must also get its benefit — exams that survive bad internet |
| Privacy and confidentiality | Collect only what is needed, protect it, delete it on time | Netflix ratings "anonymised" by removing names were re-identified by linking them with public reviews [@narayanan2008] | Video is analysed on the device; only short fragments go to the server; recordings are deleted 30 days after the decision |
| Honesty and integrity | No fabrication, falsification or hidden failures | In a meta-analysis about 2 % of scientists admitted fabricating or falsifying data at least once [@fanelli2009] | The team article reported two client defects and the lost last answer in 5 of 6 reload runs [@team2026article] |
| Responsibility / fidelity | Researchers answer for the consequences of their work and manage conflicts of interest | Proctoring vendors promised security, but their protections could be bypassed [@burgess2022] | The developers are also the evaluators, so the analysis plan is fixed in advance and the limitations are stated |

## 1.3 The author's research and why its ethics changes

The author's diploma project, built by a team of four, is a web system for written and oral online exams that keeps working without internet. Every answer and proctoring event is first saved in the browser (IndexedDB) and sealed into a SHA-256 hash chain with HMAC; the server checks the chain and stores events append-only. Proctoring runs on the student's device (MediaPipe in a Web Worker), only risk fragments and random control fragments of the recording are uploaded, a network drop is never a violation, and a human examiner makes the decision [@examrepo2026]. The research has two stages with very different ethical status.

**Stage (a): the network-emulation experiment (done).** The team ran 31 scripted runs on one virtual machine: Chrome was controlled by Playwright, the camera and microphone were emulated, network loss was simulated, and "1 000 students" were generated by a load script [@team2026article]. No person answered questions, no face or voice was recorded, and the accounts were seeded test accounts. The Belmont Report is a framework for "research involving human subjects"; here no living person was observed, asked or affected, so there were no human subjects, no personal data and no risk to anyone. That is why no ethics committee approval or consent forms were needed. The same reasoning was used in the author's earlier computational study (PW6). Ethics still applied to the *reporting*: the results had to be complete and honest (Section 6).

**Stage (b): the pilot with real students (planned).** The team article ends with the plan to test the system "on real networks of students from remote regions of Kazakhstan" and in Firefox and Safari [@team2026article]. This changes everything. The pilot will record faces, voices and screen events of real people, compute risk scores about them and keep fragments on a server. The participants are students, who depend on their teachers for grades — a classic power relation. Some of the data are close to biometric data. The participants live in regions with weak internet, which is exactly why they are chosen, but which also makes them a group that can easily be burdened. From this moment the study needs institutional approval before it starts (APA Standard 8.01, Institutional Approval), informed consent (Standards 8.02 and 8.03) and a data-protection plan that follows the law of Kazakhstan [@apa2017; @kz2013pdl]. Sections 2–6 build this plan principle by principle. Figure 1 shows how the principles become concrete design decisions.

![Figure 1. From principles to design: Belmont principles, APA General Principles and the decisions they lead to in the platform and the pilot](figures/fig1_principles_map.png){width=88%}
