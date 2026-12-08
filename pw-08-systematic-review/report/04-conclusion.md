
# 4 Conclusion

This systematic review, carried out according to PRISMA 2020, analysed 43 studies on online exams under unstable connectivity selected from 544 records in OpenAlex and arXiv. All objectives were achieved: the search and selection are documented and reproducible, the characteristics of every study were extracted, and the findings were synthesised into four themes.

The answers to the research questions are as follows. (RQ1) Connection failures are one of the most frequently reported problems of proctored online exams in many countries; they disrupt exams, cause anxiety about invalidation and affect up to more than half of the examinees in some settings. (RQ2) Designers reduce the network load of proctoring by analysing video on the device, taking snapshots or monitoring only browser events, but only two designs let the exam continue without the network, and neither is implemented and evaluated. (RQ3) Exam records are made tamper-evident with blockchain ledgers or hashed logs on the server; one controlled experiment from Kazakhstan shows a gain in auditability, while records created on a disconnected device are not addressed. (RQ4) No study combines offline continuation, on-device proctoring and a verifiable event log, and no system has been evaluated under network failures.

The scientific novelty of the review lies in the first systematic mapping of online exam research from the perspective of connectivity and record integrity, which reveals the gap between these two lines of work. Its practical value is a set of requirements — local-first answers, on-device proctoring, a hash-chained log verified by the server and neutral treatment of disconnections — that are used in the design of the diploma exam platform. The review is limited by two open data sources, a single reviewer and abstract-level assessment. Future research should evaluate exam systems under controlled network faults, compare hash-chained logs with blockchain solutions, include oral exams and run pilots with students in remote regions of Kazakhstan.

**Conflict of interest:** The author declares no conflict of interest. The author is a member of the team that develops the exam platform discussed in sections 3.5–3.6; the platform was not among the reviewed studies.

**Funding:** This research received no external funding.

**Acknowledgements:** The author thanks the diploma project team (S. Zholdygaliev, R. Yermukhan, S. Kamalova) for discussions of the requirements.

**Notice on the use of artificial intelligence technologies:** An AI assistant (Claude, Anthropic) was used to help write the search and analysis scripts and to edit the language. The author defined the questions and criteria, checked every screening decision and every reference, and takes full responsibility for the content.

