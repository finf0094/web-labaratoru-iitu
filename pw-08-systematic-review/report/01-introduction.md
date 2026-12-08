
# 1 Introduction

Online exams became a normal form of assessment in universities after 2020, and the share of students who admit cheating in them is high [@newton2024]. Universities therefore use online proctoring: supervision through the webcam, the microphone and software that flags suspicious behaviour [@nigam2021]. Most proctoring systems stream video to a server and need a stable channel; for the systems used in Kazakhstan the requirement is estimated at about 1 Mbit/s, which remote settlements often do not have [@shaushenova2021; @nurpeisova2023]. For a student with a weak connection a technical failure becomes an academic problem: the session can close, answers given after the drop can be lost, and the drop itself can look like misconduct. Students name exactly this — the invalidation of an exam because of an unstable connection — as their main worry about proctoring [@meulmeester2021]. Automated flags are also known to be unreliable and unevenly accurate for different groups of students, so they should be treated as evidence for a human examiner rather than as a verdict [@coghlan2021; @yoderhimes2022].

Existing reviews of online proctoring concentrate on the detection of cheating: face and gaze tracking, object detection, biometrics and their accuracy [@nigam2021; @alhoqani2025; @beevi2025]. They mention infrastructure and privacy as challenges but do not systematise how an exam system can keep working when the network fails and how it can keep the records collected offline trustworthy. Software engineering offers an answer to the first question — the *local-first* approach, in which data are written on the device first and synchronised later [@kleppmann2019] — and security research offers an answer to the second — audit logs whose entries are linked by hashes, so that any later change is detected [@schneier1999]. It is not known how far these ideas have reached online exam systems.

This review is part of a diploma project in which a team develops a web system for written and oral online exams that continues to work without the internet: every answer and proctoring event is first saved in the browser and sealed into a hash-chained log, which the server verifies [@zholdygaliev2026draft]. The review provides the evidence base for the design of this system.

**Aim.** To identify, classify and critically assess the approaches that keep an online exam going and keep exam records trustworthy under unstable connectivity.

**Research questions.**

* **RQ1.** How does unstable connectivity affect proctored online exams, according to empirical studies?
* **RQ2.** Which design approaches reduce the dependence of exam delivery and proctoring on the network?
* **RQ3.** Which mechanisms make exam records tamper-evident, and how are they evaluated?
* **RQ4.** What gaps remain for a browser-based, offline-capable, proctored exam system?

**Hypothesis.** Connectivity problems are widely reported, but few studies combine exam continuity without the network with tamper-evident records, and systems are rarely evaluated under network failures.

**Objectives:** (1) to search two open scholarly databases with a documented Boolean strategy; (2) to select studies with explicit eligibility criteria and report the flow with a PRISMA 2020 diagram; (3) to extract the design, evaluation, offline and integrity characteristics of every included study; (4) to synthesise the findings into themes, show their relationships and gaps, and derive requirements and directions for future research.

