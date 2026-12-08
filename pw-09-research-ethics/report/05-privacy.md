# 5. Privacy and Confidentiality

## 5.1 Principles and techniques

*Privacy* is a person's right to control information about themselves; *confidentiality* is the researcher's duty not to disclose what participants have shared. APA Principle E names "the rights of individuals to privacy, confidentiality, and self-determination"; Standard 4.04, Minimizing Intrusions on Privacy, says that reports include "only information germane to the purpose", and Standard 6.02 covers the storage and disposal of confidential records [@apa2017]. The ACM Code (principles 1.6 "Respect privacy" and 1.7 "Honor confidentiality") asks computing professionals to collect only the minimum necessary personal data, to set clear retention and disposal periods and to protect data against unauthorised access [@acm2018]. In Kazakhstan, the Law "On Personal Data and Their Protection" requires the consent of the data subject, limits processing to its stated purpose, defines biometric data as a separate kind of personal data and requires personal data to be stored in a database located in Kazakhstan [@kz2013pdl]. The GDPR contains the same ideas: data minimisation and storage limitation (Article 5(1)(c, e)), special protection of biometric data used to identify a person (Article 9) and data protection by design (Article 25) [@gdpr2016].

The main techniques are:

* **Data minimisation** — do not collect what the research question does not need.
* **Anonymisation** — remove the link to the person so that it cannot be restored. It is harder than it looks: Netflix ratings without names were re-identified by linking them with public reviews [@narayanan2008]. Faces and voices cannot be anonymised while they are still faces and voices.
* **Pseudonymisation** — replace names with codes and keep the key separately; the data are still personal, but a leak of the dataset alone does not reveal identities.
* **Encryption** — in transit (TLS) and at rest (encrypted disks, encrypted keys).
* **Access control and retention** — only the people who need the data see them, and the data are deleted when the purpose is achieved.

## 5.2 Data in the pilot

Table 5 lists what the platform collects and how each item is protected; Figure 3 shows where the data go.

: Table 5. Data inventory of the pilot: what, where, how long, how protected

| Data | Where processed | Sent to server? | Kept for | Protection |
|------------------|----------------------|--------------|----------------------|------------------------|
| Continuous camera and microphone stream | Student's device (on-device detector in a Web Worker) | No | Ring buffer: last ~3 minutes in 10 s chunks, older chunks erased | Never leaves the device |
| Video/audio fragments (risk moments, random control fragments) | Device, then server analysis of one frame per second | Yes, when the network allows | Deleted 30 days after the examiner's decision (default `RETENTION_DAYS`) | TLS; examiner sees only own exams; hourly deletion job |
| Event log (answers, focus, hints, markers) | Device and server | Yes | Kept (evidence of answers) | SHA-256 hash chain + HMAC; append-only on the server |
| Risk score and markers | Server | — | With the attempt | Only sorts the queue; never a verdict |
| Account data (name, e-mail) | Server | — | University rules | Argon2id passwords, hashed session tokens |
| Pilot research dataset | Research team | — | Until the thesis defence, then deleted | Pseudonymous codes; no video; key kept separately |

![Figure 3. Data lifecycle in the pilot: what stays on the device, what reaches the server, who decides and when recordings are deleted](figures/fig3_data_lifecycle.png){width=88%}

Several of these protections already exist in the code. Recordings are removed by a worker job that runs every hour and deletes fragments (and what the models saw in them) a set number of days after the decision; an attempt still waiting for review keeps its evidence, and the event log itself is kept [@examrepo2026]. Attempt keys are stored encrypted with AES-256-GCM under a master key, offline exam packages are sealed with AES-256-GCM, passwords use Argon2id, and the browser is allowed to use the camera and microphone only for the exam site. The team's principles forbid sending student data to external AI services or large language models: "only local models; students' data stay on our server" [@examrepo2026]. The planned voice check (comparing a speaker's voice with a reference) would turn the system into biometric *identification*, which both Kazakh law and the GDPR treat as especially sensitive; the pilot does not include it.

An honest privacy review also shows gaps that must be closed before the pilot. The architecture document planned encrypted object storage, but the current version keeps recordings as files on the server, so the server disk must be encrypted. Nightly database dumps are kept for 14 days, and an optional rsync copy of the recordings exists, so the 30-day deletion rule must also reach the backups, otherwise "deleted" data live on in copies [@examrepo2026].

## 5.3 Dilemma 4: "Please delete my recording"

*Scenario.* After the pilot exam a student writes: "I did not like being filmed. Delete my video."

*Analysis.* Two duties meet. For research, the right to withdraw is unconditional (APA 8.02; GDPR Article 7(3)) [@apa2017; @gdpr2016]. For an exam, however, fragments are evidence: deleting them before the examiner's decision could hide a violation or, more often, remove the evidence that clears the student. The platform therefore keeps recordings of undecided attempts and deletes them only after the decision.

*Decision.* Separate the two roles of the data. The research copy (the pseudonymous dataset and any excerpts) is deleted immediately and the student is excluded from the analysis. Because the pilot uses a practice exam, there is no exam need to keep the fragments either, so the examiner decides at once and the recordings are deleted. The event log stays, because it contains the student's answers. The student receives a written confirmation of what was deleted and what was kept and why.

## 5.4 Dilemma 5: a teacher wants to use the recordings for something else

*Scenario.* An examiner finds a fragment in which a student clearly uses a phone and wants to show it at a lecture "as an example", or to give the fragments to another team to train a cheating detector.

*Analysis.* Both uses break purpose limitation: the student agreed to proctoring of an exam and to a research pilot, not to teaching material or model training. Showing a recognisable face in a lecture would damage the student's dignity, and APA Standard 4.07 forbids using confidential information for teaching without consent or adequate disguise [@apa2017]. Giving the data to another team would also contradict the team's own decision not to collect training data [@examrepo2026].

*Decision.* No. A new purpose needs a new, specific consent, and even then a fragment for teaching should be replaced by a staged recording with volunteers. The consent form (Appendix A) lists the allowed uses, and everything else is excluded by default.
