# 6. Honesty and Integrity in Conducting and Reporting Research

## 6.1 The principle

Honesty is the condition that makes every other result meaningful. APA Principle C, Integrity, asks researchers to "promote accuracy, honesty, and truthfulness" and not to "steal, cheat, or engage in fraud, subterfuge, or intentional misrepresentation of fact" [@apa2017]. The Standards are concrete: 8.07 allows deception only when it is justified by significant value and there is no non-deceptive alternative, and it must be explained afterwards; 8.10 says "psychologists do not fabricate data" and that significant errors in published data must be corrected; 8.11 forbids plagiarism; 8.14 requires sharing data for verification. The ACM Code (1.3 "Be honest and trustworthy" and 2.5 "Give comprehensive and thorough evaluations of computer systems and their impacts, including analysis of possible risks") applies the same idea to software evaluation [@acm2018]. Misconduct is not rare: in Fanelli's meta-analysis about 2 % of scientists admitted fabricating or falsifying data at least once, and many more admitted questionable research practices [@fanelli2009].

Dishonesty also takes quiet forms: dropping "failed" runs, reporting only the best configuration, presenting a lab result as if it came from the real world, or describing a system as more secure than it is. In proctoring this is especially dangerous, because vendors' promises of security turned out to be easy to bypass [@burgess2022].

## 6.2 How the team article handled honesty

The team article is a useful example of honest reporting [@team2026article]:

* **Failures are reported.** The experiment found two client defects: the "Answer saved" label appeared 4–22 ms after the click, before the write to IndexedDB had finished, and when the network was up but only the server was unreachable, delivery took 9 945–19 133 ms because of exponential back-off. In the edge scenario where the page was reloaded at the moment of answering, the last answer was not saved in 5 of 6 runs. All of this is in the paper, with recommendations for fixing it.
* **Limitations are stated.** One virtual machine with emulated network, Chrome only, an emulated camera ("so the accuracy of proctoring was not evaluated"), 2–6 runs per scenario, a load test without video uploads.
* **The security claim is limited.** The log *detects* tampering (3 of 3 runs, exactly at the changed event) but does not *prevent* it, because a key can be extracted from a compromised device. The repository README says the same: the server checks "cannot prove what happened on the device" [@examrepo2026].
* **Everything is reproducible.** The scenarios are scripted, and all 344 unit and integration tests are part of the project.

## 6.3 Integrity in the pilot

For the pilot the team commits in advance to: (1) a written analysis plan fixed before data collection — what counts as a lost answer, how delivery time and false-flag rates are calculated, which subgroups are compared; (2) reporting every session, including those that crashed or were withdrawn (counted, not analysed); (3) no deception — participants know that the session is a test of the system; (4) reporting subgroup differences even if they are unfavourable; (5) declaring the conflict of interest: the developers evaluate their own system; (6) disclosing the use of AI assistants in development, which the team uses openly [@examrepo2026]. The hash-chained event log helps here too: the research data come from an append-only log, so changing a result after the fact would break the chain.

## 6.4 Dilemma 6: "Let's leave out the failed runs"

*Scenario.* Before submitting the article, someone proposes to remove the five reload runs that lost the last answer: "It is an edge case, it spoils the headline '0 answers lost', and we have fixed it anyway."

*Analysis.* Removing the runs would be falsification by omission (APA 8.10; ACM 2.5) [@apa2017; @acm2018]. The headline would also become misleading: the honest statement is that no *confirmed* answer was lost, while an answer not yet written to the device at the moment of a reload could be lost. Readers who build a real exam system need exactly this information. Being "fixed later" does not change what was measured.

*Decision.* Keep the runs, report them with the defect and the fix, and phrase the main result precisely — as the team did [@team2026article]. If a fix is tested later, it is reported as a new result, not as a correction of the old data.
