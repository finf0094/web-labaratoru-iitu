
# 2 Materials and methods

**Protocol and reporting.** The review follows the PRISMA 2020 statement for reporting systematic reviews [@page2021prisma] and the guidelines of Kitchenham and Charters for systematic reviews in software engineering [@kitchenham2007]. The research questions, sources and queries were fixed before the search and the eligibility criteria before the eligibility assessment; no separate protocol was prepared and the review was not registered. The scripts, queries, screening decisions and coding form are published with the report. The completed PRISMA 2020 checklist is given in Appendix A. The review is qualitative: the included studies are too different in design and outcomes for a meta-analysis, so the MOOSE recommendations [@stroup2000moose] were used only for the reporting of the search and of the study characteristics.

**Eligibility criteria.** The criteria are given in Table 1. They were designed to answer RQ1–RQ4: a study is relevant if it concerns online or remote exams *and* either connectivity (failures, bandwidth, offline operation) or the integrity of exam records.

: Table 1. Eligibility criteria

| Element | Inclusion | Exclusion |
|------------|-----------------------------------------|------------------------------------|
| Population / context | Online, remote or computer-based exams in education and certification | Paper exams and invigilation of exam rooms by cameras (E1); online courses without exams (E1) |
| Concept | Connectivity problems, bandwidth, offline operation or disconnection handling; or mechanisms that protect exam records (logs, hashes, ledgers) | Only cheating detection accuracy, pedagogy or perceptions without these aspects (E2) |
| Study type | Empirical studies (surveys, case studies, experiments), system designs with or without evaluation, reviews | Course pages, blogs, guides; a second report of the same study (E3) |
| Time and language | Published 2015–2026; title and abstract in English | Records without an abstract |

*Note: compiled by the author.*

**Information sources.** Two open sources were searched on 8 December 2026: OpenAlex, an open index of more than 250 million scholarly works that aggregates Crossref, PubMed, institutional repositories and preprint servers [@priem2022openalex], and the arXiv API for computer science preprints. Scopus and Web of Science were not accessible to the author; the consequences are discussed in the limitations. Reference lists of the included studies were not searched (no snowballing).

**Search strategy.** Three OpenAlex queries were matched against titles and abstracts (filter `title_and_abstract.search`, publication years 2015–2026, types article, preprint, conference paper, book chapter and review), and two arXiv queries were matched against abstracts (Table 2). The queries combine three concept blocks: *exam* terms, *proctoring or integrity* terms and *connectivity or offline* terms.

: Table 2. Search strategy and the number of records returned

| ID | Source | Query (Boolean) | Records |
|-----|----------|---------------------------------------------|-------|
| Q1 | OpenAlex | ("online exam" OR "online examination" OR "e-exam" OR "remote exam") AND (proctoring OR invigilation) AND (offline OR connectivity OR "internet connection" OR bandwidth OR disconnection) | 47 |
| Q2 | OpenAlex | ("online exam" OR "e-assessment" OR "computer-based assessment") AND ("offline-first" OR "local-first" OR "offline mode" OR "intermittent connectivity") | 4 |
| Q3 | OpenAlex | proctoring AND ("tamper-evident" OR "hash chain" OR "audit log" OR integrity) AND exam | 456 |
| A1 | arXiv | abs:proctoring AND (abs:exam OR abs:examination) | 36 |
| A2 | arXiv | abs:"online exam" AND (abs:offline OR abs:connectivity OR abs:network) | 1 |
| | | **Total** | **544** |

*Note: compiled by the author; the full log is in* `search/search_log.json`.

**Selection process.** Duplicates were removed automatically by DOI and by the normalised title. Screening had two stages. In stage 1 a transparent rule was applied to all titles and abstracts: a record went on only if its text contained an exam term *and* a connectivity, offline or record-integrity term (for example *bandwidth*, *disconnect*, *offline*, *hash*, *tamper*, *blockchain*, *audit log*; the full lists are in `search/screen.py`). Records without an abstract were excluded at this stage because they could not be assessed. In stage 2 the author read the title, abstract and metadata of every remaining record and decided on eligibility against Table 1, recording an exclusion reason (E1–E3). One reviewer made all decisions; the decisions are stored in `search/manual_screening.json` so that they can be checked by another person.

**Data collection and data items.** For each included study the author extracted: year, country of the authors (from OpenAlex affiliations), venue, design (survey, case study, system design, experiment, review), *evidence of evaluation* (no evaluation reported; functional test or pilot; controlled experiment or simulation; survey or qualitative data; review), whether the exam *continues without the network*, the *mechanism protecting the records*, and the main reported outcome (data loss, completion, connectivity problems, accuracy, auditability, cost). Data were taken from the abstracts and metadata; full texts were not available for most studies.

**Risk of bias and certainty.** No formal risk-of-bias tool fits such a mixed set of surveys and prototypes. Instead, the strength of evidence of each study was graded by its design and evaluation (the evidence levels above), and the certainty of each theme was judged as *high*, *moderate* or *low* from the number of studies, their evidence levels and the consistency of their findings. No effect measures were calculated (PRISMA item 12 is not applicable).

**Synthesis.** A thematic synthesis was performed following Braun and Clarke [@braun2006]: the coded characteristics and outcomes were grouped into candidate themes, which were reviewed against the research questions and named. The four resulting themes (T1–T4) are presented with tables and figures; relationships between themes and gaps were identified by mapping each design study to four capabilities required by the diploma system (Figure 4). All steps are reproducible with the Python scripts in the `search/` folder.

