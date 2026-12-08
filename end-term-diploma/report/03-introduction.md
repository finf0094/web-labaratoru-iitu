# INTRODUCTION

**Relevance of the topic.** After 2020 online examinations became a normal form of assessment at universities. At the same time the share of students who admit cheating in online exams grew from 29.9 % to 54.7 % [@newton2024], so universities use online proctoring — supervision of the exam through the camera, the microphone and software that detects suspicious behaviour [@hussein2020; @nigam2021]. Proctoring systems, however, are designed for a stable connection. In Kazakhstan they are estimated to need a channel of about 1 Mbit/s [@shaushenova2021], and fixed broadband reaches only a small part of households, while about 40 % of the population lives in rural areas where access is more limited [@freedomhouse2024]. For a student with a weak connection a technical failure turns into an academic one: in Platonus with Examus proctoring an interrupted session is closed and only the answers given before the drop are graded [@platonus], and in logs of 675 exam attempts the mean score during a connection failure fell from 77.8 % to 10.0 % [@yaghi2026]. Students report fear of an unstable connection and of an annulled exam [@meulmeester2021; @tandel2025].

**Current state of the problem.** A systematic review of 513 records from OpenAlex and arXiv carried out for this project found 43 relevant studies. Sixteen of them describe connectivity as a barrier to fair exams, but only five deal with continuing the exam without the network, and only two designs actually let the exam continue offline — neither of them implemented and evaluated [@keyamo2024; @mammadov2026]. Foreign products that work without the network (ExamSoft Examplify, Inspera) require an installed application [@examsoft; @inspera]; Kazakhstani systems (Platonus with Examus, OES, Proctor SU, the computer-based UNT) do not declare an offline mode at all [@platonus; @oes; @nurpeisova2023; @egovunt]. Oral exams are held synchronously over a video call and fully depend on its quality [@okada2015; @akimov2020].

**Goal of the project** — to develop a web-based system for written and oral online examinations with adaptive proctoring that does not lose answers and does not treat the student as a violator when the Internet connection is unstable.

**Statement of the problem (objectives).** To reach the goal the following tasks are solved:

1. to analyse the subject area, the statistics of connectivity and the existing research on online proctoring;
2. to compare foreign and Kazakhstani analogues and to identify their limitations;
3. to formulate functional and technical requirements for the system;
4. to design a local-first architecture with a tamper-evident event log and on-device proctoring;
5. to develop the web client, the server, the mobile second-camera application and the oral-exam module;
6. to evaluate the system experimentally under emulated network failures and load;
7. to estimate the economic effectiveness of the project.

**Object of the research** — the process of conducting online examinations at universities and schools under unstable Internet connections.

**Subject of the research** — methods and software architecture for preserving exam answers and proctoring evidence during network failures and for detecting changes of the data stored on the student's device.

**Theoretical significance.** The project combines three directions that in the literature develop separately — lightweight proctoring, offline exam delivery and auditable records — into one architecture. It applies the local-first principle [@kleppmann2019] and tamper-evident logging [@schneier1999; @crosby2009] to online examinations, and formulates the principle that a network drop is never a violation.

**Practical significance.** The system can be used by universities and schools of Kazakhstan for exams of students in regions with weak Internet: the exam continues in an ordinary browser without installation, answers are saved on the device in tens of milliseconds and are delivered after the connection returns, and the examiner sees risk fragments instead of a full video stream. The first experiment with the prototype (31 runs, 143 answers given offline) did not lose any confirmed answer [@zholdygaliev2026].

**Methods of the research:** systematic literature review according to PRISMA 2020 [@page2021prisma], comparative analysis of analogues, design science research [@hevner2004], UML modelling [@omg2017uml], experiment with network emulation and load testing.

**Structure of the project.** The explanatory note consists of an introduction, four chapters, a conclusion, a list of references and appendices. Chapter 1 gives the theoretical background: the subject area, the review of foreign and domestic research, the comparison of analogues, the requirements, the goal and the novelty of the project. Chapter 2 describes the design and development of the system, Chapter 3 the experimental evaluation, and Chapter 4 the economic effectiveness. This document contains the introduction and Chapter 1.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```
