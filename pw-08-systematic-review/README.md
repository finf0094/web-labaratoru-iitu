# Practical Work 8 — Write and Present the Systematic Review

**Тема обзора:** *Online examinations under unstable connectivity: a PRISMA-guided systematic review of proctoring, platform architecture and record integrity.* Это систематический обзор по теме диплома: что известно об онлайн-экзаменах при плохом интернете, как делают прокторинг, который меньше зависит от сети, как экзамен продолжают без сети и как защищают записи от подмены.

Оформление — по шаблону журнала «Вестник ВКТУ» (EKTU Bulletin): МРНТИ, название и аннотации на трёх языках, Palatino Linotype 10 pt, поля 3 см, «Сведения об авторе».

## Что просило задание и где это выполнено

| Требование | Где |
|---|---|
| 1. Чёткий вопрос / гипотеза | Раздел 1: RQ1–RQ4 и гипотеза |
| 2. Цели, методы, критерии | Раздел 1 (цели), раздел 2, табл. 1 (критерии включения и исключения) |
| 3. Базы данных | Раздел 2, табл. 2: OpenAlex (3 запроса) и arXiv (2 запроса), дата поиска, число записей |
| 4. Качественный синтез, темы, связи, пробелы | Разделы 3.3–3.5: темы T1–T4 (табл. 4), рис. 3–4, пробелы G1–G6 (табл. 5) |
| 5. Структура по PRISMA | Приложение A: чек-лист PRISMA 2020 с указанием, где выполнен каждый пункт |
| 6. Introduction, Methods, Results, Discussion, Conclusion, не меньше 8–10 стр. | Готовый docx — 20 страниц |
| 7. Таблицы, рисунки, PRISMA flow diagram | Рис. 1 (PRISMA flow), рис. 2–4, табл. 1–5, таблица всех 43 исследований (табл. 3) |
| 8. Импликации, ограничения, будущие исследования | Раздел 3.6 и Conclusion |
| 9. Шаблон EKTU | Профиль `ektu` в `common/make_reference_docx.py`, трёхъязычная шапка в `report/00-front.md`, `report/06-authors.md` |

## Как устроен поиск (всё воспроизводимо)

| Скрипт | Что делает | Результат |
|---|---|---|
| `search/openalex_search.py` | Запросы Q1–Q3 к OpenAlex и A1–A2 к arXiv | `records_raw.json` (544 записи), `search_log.json` |
| `search/screen.py` | Удаляет дубликаты, применяет правила отбора по ключевым словам и ручные решения из `manual_screening.json` | 513 → 108 → **43 включено** (`screening_result.json`) |
| `search/coding.py` | Кодирует каждое исследование: тема, дизайн, оценка, офлайн, целостность | `extraction.csv` / `extraction.json` |
| `search/make_bib.py` | Собирает `references.json` (метаданные из OpenAlex) | 57 источников |
| `search/make_tables.py` | Таблица 3 (все 43 исследования) | `report/03b-included-studies.md` |
| `figures/make_figures.py` | PRISMA, годы и темы, тепловая карта доказательности, матрица возможностей | `figures/fig1–4` |

## Как собрать

```bash
pip install matplotlib
./build.sh pw-08      # заново строит таблицу 3 и рисунки, потом docx
# заново выполнить поиск (нужен интернет):
python3 pw-08-systematic-review/search/openalex_search.py && python3 pw-08-systematic-review/search/screen.py && python3 pw-08-systematic-review/search/coding.py
```

**Что заполнить перед сдачей:** код МРНТИ (сейчас стоит заглушка) и e-mail в шапке и в «Сведениях об авторе». Эти поля специально оставлены пустыми.
