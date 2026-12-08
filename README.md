# Research Methods — PW7–PW11 и End of Term (IITU)

**Студент:** Kulush Askhat, группа IT1CCO-2402IS.

Все работы сделаны на тему дипломного проекта:

> **Development of a Web-Based System for Written and Oral Online Examinations with Adaptive Proctoring under Unstable Internet Conditions**
>
> *Веб-система для письменных и устных онлайн-экзаменов с адаптивным прокторингом, которая не теряет ответы при обрыве интернета.*

Отчёты написаны на английском, как и задания.

## Работы

| Папка | Работа | Что внутри |
|---|---|---|
| [`pw-07-critical-evaluation/`](pw-07-critical-evaluation/) | **Practical Work 7.** Critical evaluation of research | Критический разбор двух статей по онлайн-прокторингу |
| [`pw-08-systematic-review/`](pw-08-systematic-review/) | **Practical Work 8.** Systematic review (PRISMA 2020) | 513 записей из OpenAlex и arXiv → 43 исследования, 4 темы, статья в формате EKTU |
| [`pw-09-research-ethics/`](pw-09-research-ethics/) | **Practical Work 9.** Research ethics | Этика прокторинга: согласие, персональные данные, протокол пилота |
| [`pw-10-peer-review/`](pw-10-peer-review/) | **Practical Work 10.** Peer review simulation | Рецензия на статью команды про exam platform |
| [`pw-11-data-visualization/`](pw-11-data-visualization/) | **Practical Work 11.** Visualization of research data | 12 рисунков без bar/pie/line, интерактивный дашборд, 11 UML-диаграмм платформы |
| [`end-term-diploma/`](end-term-diploma/) | **End of Term.** Первая часть дипломного проекта | Титульные листы из шаблона, аннотации на 3 языках, введение, теоретическая глава (8 таблиц, 10 диаграмм, 13 аналогов), заключение, 63 источника |
| [`common/`](common/) | Общие файлы | Стили цитирования (`csl/`), шаблоны оформления Word (`make_reference_docx.py`) |
| [`build.sh`](build.sh) | Сборка | Собирает все отчёты в DOCX |

В каждой папке есть:

* готовый Word-файл `KulushAskhat_IT1CCO-2402IS_<работа>.docx` — его можно сдавать;
* текст отчёта в Markdown (`report/*.md`), удобно читать прямо на GitHub;
* `README.md` — что требовало задание и где это выполнено;
* `explanation.md` — шпаргалка для защиты (цифры, вопросы и ответы);
* `speech.md` — текст выступления примерно на 7 минут.

## Как пересобрать отчёты

```bash
pip install python-docx docxcompose pandas matplotlib networkx geopandas==0.14.4 pycountry squarify plotly wordcloud playwright
sudo apt install pandoc graphviz libreoffice poppler-utils
./build.sh              # собрать всё
./build.sh pw-11        # собрать только PW11
./build.sh end-term     # собрать только End of Term
```

На Windows запускайте через **Git Bash** или **WSL** (`bash build.sh`).

Для каждой папки скрипт читает `build.conf` (имя файла, профиль оформления, стиль цитирования), при необходимости строит рисунки, затем Pandoc собирает текст: ссылки вида `[@ключ]` превращаются в ссылки по стилю IEEE (в PW8 — APA), список литературы берётся из `references.json` в папке работы.

## Как редактировать

* **Текст** — правьте `.md` в папке `report/`, затем `./build.sh <папка>`.
* **Ссылка на источник** — `[@ключ]`, несколько сразу — `[@a; @b]`. Ключи смотрите в `references.json` этой работы.
* **Новый источник** — добавьте запись в `references.json` в формате CSL-JSON (можно экспортировать из Zotero: *File → Export Library → CSL JSON*).
