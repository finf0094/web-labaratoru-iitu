# Practical Work 11 — Visualization of Research Data

**Тема отчёта:** *Visualising the Evidence and the Design of a Web-Based Exam Platform that Keeps Working under Unstable Internet* — визуализация данных нашего диплома: литература по онлайн-экзаменам и результаты эксперимента из статьи команды. Ещё 11 UML-диаграмм платформы.

## Что просило задание и где это выполнено

| Требование | Где |
|---|---|
| 1. Датасет по теме, очистка (дубликаты, пропуски, форматы), приложить файлом | Раздел 2, табл. 1–3; файлы `data/literature_records.csv` (513 записей) и `data/experiment_results.csv`, скрипт `data/prepare_data.py`, отчёт об очистке `data/cleaning_report.json` |
| Не строить bar / hist / line / pie / scatter | Ни одного такого графика в отчёте нет (ПРИМЕЧАНИЕ: внутри интерактивного дашборда есть простые панели, но это отдельный п. 8) |
| 1) Process diagram | Рис. 1: проблема → гипотеза → сбор данных → анализ → вывод, с петлёй исправления дефектов |
| 2) Conceptual framework | Рис. 2: независимые переменные → механизмы → зависимые переменные, модераторы |
| 3) Box plots + heatmap | Рис. 3 (box plots), рис. 4 (корреляционная матрица Спирмена) |
| 4) Comparative illustrations | Рис. 5 (таблица аналогов с цветовой кодировкой), рис. 6 (dumbbell: min–max времени доставки) |
| 5) Infographics, timeline | Рис. 7: визуальный абстракт + таймлайн развития области |
| 6) Geographic | Рис. 8: карта мира по странам авторов, Казахстан выделен |
| 7) Network | Рис. 9: сеть совместной встречаемости 14 понятий |
| 8) Interactive | Рис. 10 + файл `figures/fig10_dashboard.html` (Plotly, работает офлайн) |
| 9) Journey map | Рис. 11: путь студента / системы / преподавателя при обрыве сети |
| 10) Literature review map | Рис. 12: treemap 43 исследований из ПР8 по темам |
| 11) UML, минимум 8 диаграмм | Раздел 4: **11 диаграмм** (use case, class, component, deployment, sequence, activity, state machine, object, package, timing, communication), рис. 13–23 |
| 12) Скриншот всего workspace + открытые ссылки | Приложение A (11 скриншотов редактора PlantUML), табл. 6 и `uml/links.md` (ссылки на plantuml.com) |

## Файлы

| Путь | Что это |
|---|---|
| `KulushAskhat_IT1CCO-2402IS_PW11.docx` | Готовый отчёт |
| `report/*.md` | Текст по разделам |
| `data/` | Датасеты (CSV), скрипт подготовки, отчёт об очистке, частоты понятий |
| `figures/make_figures.py` | Все 12 рисунков и дашборд (matplotlib, networkx, geopandas, plotly, graphviz) |
| `uml/*.puml`, `uml/render_uml.py`, `uml/links.md` | Исходники UML, рендер и скриншоты редактора, ссылки |
| `references.json` | Литература (19 источников) |
| `explanation.md`, `speech.md` | Шпаргалка и текст выступления |

## Как собрать

```bash
pip install pandas matplotlib networkx geopandas==0.14.4 pycountry squarify plotly playwright
sudo apt install graphviz
./build.sh pw-11
# UML (нужен plantuml.jar и Java):
PLANTUML_JAR=/path/plantuml.jar python3 pw-11-data-visualization/uml/render_uml.py
```
