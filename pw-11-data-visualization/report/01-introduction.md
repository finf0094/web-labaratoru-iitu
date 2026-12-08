# 1. Introduction

A good figure lets the reader see a pattern that is hard to notice in a table [@tufte2001; @kelleher2011]. Different questions need different forms: a distribution is best shown by a box plot, a set of relations by a network, a place by a map, and a process by a flowchart [@cleveland1984]. This work uses such forms to look at the data of the author's diploma project.

The diploma project is an exam platform for universities and schools in Kazakhstan where the Internet is often slow or unstable. The student writes or speaks the exam in a browser. Every answer is first saved on the device in a local event log, chained with SHA-256 hashes and signed, and then sent to the server when the network allows. Proctoring runs on the student's device, and only short risk fragments go to the server; a person, not the algorithm, makes the final decision [@examrepo2026; @zholdygaliev2026draft].

The visualisations answer three research questions:

- **RQ1.** What does the research literature on online exams look like — how it grows, where it comes from, which topics it covers and which it misses?
- **RQ2.** How well does the platform keep answers when the network fails, compared with known systems?
- **RQ3.** How is the platform built and how does it behave (shown with UML diagrams)?

Section 2 describes the datasets and their cleaning. Section 3 presents ten kinds of visuals and explains what each one shows. Section 4 presents eleven UML diagrams. Section 5 sums up the findings.
