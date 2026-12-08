# 7. Ethical Guidelines as a Foundation for Decisions

## 7.1 Overview of the main guidelines

**The Belmont Report (1979)** was written by the US National Commission for the Protection of Human Subjects after the Tuskegee scandal. It has three parts: A. Boundaries between Practice and Research; B. Basic Ethical Principles (respect for persons, beneficence, justice); C. Applications (informed consent, assessment of risks and benefits, selection of subjects) [@belmont1979]. It is short and general on purpose: it gives "an analytical framework" rather than detailed rules. Part A matters for the pilot: an exam is *practice* (the normal work of a university), while testing the platform is *research*, and the two must not be mixed up — a student must not think that the pilot is an ordinary part of the course.

**The APA Ethics Code (2002, amended 2010 and 2016)** has five aspirational General Principles (A–E) and enforceable Ethical Standards. Section 8, Research and Publication, is the most relevant: 8.01 institutional approval, 8.02 informed consent, 8.03 consent for recording voices and images, 8.04 student participants, 8.07 deception, 8.08 debriefing, 8.10 reporting results, 8.14 sharing data [@apa2017]. It was written for psychologists, but proctoring studies observe human behaviour under stress, so it fits well.

**Guidelines for computing, AI and educational technology.** The **ACM Code of Ethics and Professional Conduct (2018)** applies to anyone who builds software: 1.1 contribute to society and human well-being, 1.2 avoid harm, 1.4 be fair and take action not to discriminate, 1.6 respect privacy, 2.5 give thorough evaluations of systems and their risks [@acm2018]. The **Menlo Report** adapts the Belmont principles to information and communication technology research and adds a fourth principle, respect for law and public interest [@bailey2012menlo]. The **Law of the Republic of Kazakhstan No. 94-V "On Personal Data and Their Protection"** is binding for a pilot in Kazakhstan: consent of the subject, purpose limitation, protection measures, biometric data and storage of data inside the country [@kz2013pdl]. The **GDPR** is not binding in Kazakhstan, but it is the most detailed model of data-protection practice (minimisation, storage limitation, Article 22 on decisions based solely on automated processing, Article 35 on impact assessments) [@gdpr2016]. Finally, the **EU AI Act** classifies AI systems used for "monitoring and detecting prohibited behaviour of students during tests" as high-risk (Annex III, point 3) and prohibits emotion recognition in educational institutions (Article 5) [@euaiact2024]. Neither EU act applies directly, but they show where the field is going, and the platform's design (no emotion recognition, human decision, logging) already matches them.

: Table 6. Comparison of the guidelines and what each gives to the pilot

| Guideline | Type and scope | Key ideas | What it gives to the pilot |
|---------------|-----------------|------------------------------|--------------------------------------|
| Belmont Report (1979) | Ethical framework, research with humans | Respect for persons, beneficence, justice; consent, risk–benefit, fair selection | The three questions asked of every design decision |
| APA Ethics Code (2017) | Professional code, enforceable standards | Principles A–E; Standards 8.01–8.15 | Concrete consent elements (8.02), recording (8.03), student participants (8.04), honest reporting (8.10) |
| ACM Code (2018) | Professional code for computing | Avoid harm, fairness, privacy, honest system evaluation | Duties of the developers as engineers: minimisation, retention periods, reporting risks |
| Menlo Report (2012) | Framework for ICT research | Belmont + respect for law and public interest | How to treat data from networks and devices; transparency and accountability |
| KZ Law No. 94-V (2013) | National statute, binding | Consent, purpose, protection, biometric data, local storage | Legal minimum: written consent, data kept on a server in Kazakhstan |
| GDPR (2016/679) | EU regulation, model of best practice | Minimisation, storage limitation, erasure, no solely automated decisions, DPIA | Retention rules, deletion on request, human-in-the-loop, impact assessment |
| EU AI Act (2024/1689) | EU regulation on AI | Exam proctoring = high-risk; no emotion recognition in education | Risk management, human oversight, bias testing |

## 7.2 From guidelines to decisions

Guidelines do not make decisions for the researcher; they structure the decision. In this report every dilemma was resolved in the same five steps, which can be used for new cases:

1. **Identify the people affected** — participants, examiners, other students, the university.
2. **Name the principles in conflict** — e.g. withdrawal (respect) against evidence (fairness to other students) in Dilemma 4.
3. **Check the rules** — binding law first (KZ Law No. 94-V), then professional codes (APA, ACM), then frameworks (Belmont, Menlo).
4. **Look for an option that satisfies both principles** — often by separating roles (research data vs. exam data) or adding an alternative (the usual exam format).
5. **Decide, document and be ready to explain** — the decision and its reason go into the study protocol and the report.

The guidelines also explain the platform's design principles. "The system sorts, a human decides" follows from respect for persons and from GDPR Article 22 and the AI Act's human oversight; "analysis on the device" from minimisation; "a network drop is never a violation" from justice; "only local models" from confidentiality; and the hash-chained log from integrity. Coghlan et al. conclude that online proctoring can be justified only with this kind of governance and review [@coghlan2021]. Ethics is therefore not a form to fill in after the work is done but a source of requirements for the system itself.
