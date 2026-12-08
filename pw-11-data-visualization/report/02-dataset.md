# 2. Datasets and data preparation

## 2.1 Sources

Two **secondary** datasets were used. Both are attached to the report as CSV files in the folder `data/` and can be rebuilt with `data/prepare_data.py`.

1. **Literature records** (`data/literature_records.csv`). These are the records found by the literature search of Practical Work 8 [@kulush2026review]: three queries in OpenAlex [@priem2022openalex] and two in arXiv, publication years 2015–2026, on online exams, proctoring, connectivity and integrity of exam records. The raw file has 544 records with title, year, type, venue, authors, authors' countries, citation count, DOI and abstract.
2. **Experiment results** (`data/experiment_results.csv`). This is Table 3 of the team article [@zholdygaliev2026draft]. For each network scenario it gives the number of runs, offline answers, lost answers, and the minimum, maximum and mean time of delivery to the server ($T_d$) and of confirmation in the interface ($T_{ui}$) after the connection returns.

## 2.2 Cleaning and preprocessing

Table 1 lists the cleaning steps applied to the literature records. Pandas [@mckinney2010] was used for all steps; the numbers are saved in `data/cleaning_report.json`.

| Step | What was done | Records affected |
|------------|------------------------------------------------------------|-------------|
| Remove duplicates | Same DOI or the same normalised title (lower case, no punctuation) | 31 removed (544 → 513) |
| Standardise formats | Year as integer; five type labels (journal article, conference paper, preprint, book chapter, review); spaces trimmed in titles and venues | all 513 |
| Missing abstract | Kept, but flagged with `has_abstract = False`; excluded from text measures | 48 |
| Missing country | Written as `n/r` (not reported) instead of an empty cell | 162 |
| Missing citations | arXiv gives no citation counts, so the value is left empty (not 0) to avoid a false zero | 30 |
| Derived variables | `n_authors`, `title_words`, `abstract_words`, `has_doi`, `open_access`, `kz_author`, `included_pw8`, `pw8_theme` | all 513 |

: Table 1. Cleaning and preprocessing steps for the literature dataset

The variables used in the visuals are listed in Table 2.

| Variable | Type | Meaning |
|--------------|-----------|----------------------------------------------------------|
| `year` | integer | Year of publication (2015–2026) |
| `type` | category | Publication type (5 classes) |
| `countries` | text | ISO codes of the authors' countries, or `n/r` |
| `cited_by` | integer / empty | Citations in OpenAlex |
| `n_authors`, `title_words`, `abstract_words` | integer | Size measures |
| `has_doi`, `open_access`, `kz_author` | Boolean | Has a DOI; free full text; at least one author from Kazakhstan |
| `included_pw8`, `pw8_theme` | Boolean / category | Included in the PW8 review (43 studies) and its theme T1–T4 |

: Table 2. Variables of the cleaned literature dataset

The experiment dataset is small and is shown in full in Table 3. Two rows need a note. \* In S7 the page was reloaded at the very moment of choosing an answer; the last answer, which was not yet confirmed, was lost in 5 of 6 runs because the write to IndexedDB had not finished. \*\* In S10 the time is the time the server needed to detect the changed event; the change was detected in all 3 runs. Rows without times (S7, S9) were not timed in the article. Scenarios S11 (precise save time) and S12 (load test) are summarised in the text of the article and in Figure 7.

| Scenario | Runs | Offline answers | Lost | $T_d$ min–max, ms | $T_d$ mean, ms |
|-----------------------------|----|----|----|----------|----------|
| S1 Connection lost 10 s | 3 | 15 | 0 | 78–278 | 210 |
| S2 Connection lost 30 s | 6 | 30 | 0 | 37–290 | 210 |
| S3 Connection lost 60 s | 3 | 15 | 0 | 55–295 | 137 |
| S4 Connection lost 120 s | 3 | 15 | 0 | 43–62 | 55 |
| S5 Server unreachable 60 s | 3 | 15 | 0 | 9 945–19 133 | 14 772 |
| S6 Reload without network | 3 | 6 | 0 | 51–75 | — |
| S7 Reload at the moment of answering | 6 | — | 5\* | — | — |
| S8 Tab closed and reopened | 3 | — | 0 | 539–569 | — |
| S9 Slow network (2000 ms, 51 kbit/s) | 2 | 8 | 0 | — | — |
| S10 Answer changed in IndexedDB | 3 | — | 0 | 335–346\*\* | — |

: Table 3. Experiment results of the team article (secondary data)

## 2.3 Tools

The static figures were made in Python with Matplotlib [@hunter2007], NetworkX [@hagberg2008], GeoPandas [@jordahl2020] with the Natural Earth map [@naturalearth], squarify and Graphviz; the dashboard with Plotly [@plotly2015]; the UML diagrams with PlantUML [@plantuml]. All scripts are in the folders `data/`, `figures/` and `uml/`, so every figure can be rebuilt.
