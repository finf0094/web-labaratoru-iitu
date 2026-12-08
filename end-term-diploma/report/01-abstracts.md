::: {custom-style="Centered Heading"}
АННОТАЦИЯ
:::

Целью дипломного проекта является разработка веб-системы для письменных и устных онлайн-экзаменов с адаптивным прокторингом, которая продолжает работать при нестабильном интернете. Существующие системы прокторинга рассчитаны на постоянное соединение: при обрыве связи сессия закрывается, ответы теряются, а студент попадает под подозрение. В Казахстане эта проблема особенно остра для студентов из сельских и отдалённых районов. В работе проанализировано состояние предметной области, проведён систематический обзор 43 исследований и сравнение 13 аналогов (7 зарубежных и 6 казахстанских). Показано, что ни одна существующая браузерная система не сочетает работу без сети, прокторинг на устройстве студента и защиту локальных данных от подмены. Предлагаемая система построена по принципу local-first: каждый ответ сначала сохраняется в браузере, связывается в журнал событий на хеш-цепочке SHA-256 с HMAC и отправляется на сервер после восстановления связи. Сформулированы функциональные и технические требования, цель, задачи, научная новизна и практическая значимость проекта.

**Ключевые слова:** онлайн-экзамен, прокторинг, нестабильный интернет, local-first, хеш-цепочка, IndexedDB, устный экзамен, Казахстан.

::: {custom-style="Centered Heading"}
ТҮЙІНДЕМЕ
:::

Дипломдық жобаның мақсаты – интернет байланысы тұрақсыз болғанда да жұмысын жалғастыратын, бейімделгіш прокторингі бар жазбаша және ауызша онлайн-емтихандарға арналған веб-жүйені әзірлеу. Қазіргі прокторинг жүйелері тұрақты байланысқа есептелген: байланыс үзілгенде сессия жабылады, жауаптар жоғалады, ал студент күдікке ілінеді. Қазақстанда бұл мәселе ауылдық және шалғай аудандардағы студенттер үшін ерекше өзекті. Жұмыста пәндік саланың жай-күйі талданды, 43 зерттеуге жүйелі шолу жасалды және 13 аналог (7 шетелдік және 6 қазақстандық) салыстырылды. Қолданыстағы браузерлік жүйелердің ешқайсысы желісіз жұмысты, студент құрылғысындағы прокторингті және жергілікті деректерді өзгертуден қорғауды біріктірмейтіні көрсетілді. Ұсынылған жүйе local-first қағидатына негізделген: әрбір жауап алдымен браузерде сақталып, SHA-256 және HMAC негізіндегі хэш-тізбекті оқиғалар журналына жазылады және байланыс қалпына келгенде серверге жіберіледі. Жобаның функционалдық және техникалық талаптары, мақсаты, міндеттері, ғылыми жаңалығы және практикалық маңыздылығы тұжырымдалды.

**Түйінді сөздер:** онлайн-емтихан, прокторинг, тұрақсыз интернет, local-first, хэш-тізбек, IndexedDB, ауызша емтихан, Қазақстан.

::: {custom-style="Centered Heading"}
ABSTRACT
:::

The aim of the diploma project is to develop a web-based system for written and oral online examinations with adaptive proctoring that keeps working under unstable Internet conditions. Existing proctoring systems assume a permanent connection: when the connection drops, the session is closed, answers are lost and the student becomes a suspect. In Kazakhstan this problem is especially acute for students in rural and remote areas. The work analyses the subject area, presents a systematic review of 43 studies and compares 13 analogues (7 foreign and 6 Kazakhstani). It shows that no existing browser-based system combines work without the network, proctoring on the student's device and protection of local data against tampering. The proposed system follows the local-first principle: every answer is first saved in the browser, chained into an event log with SHA-256 hashes and HMAC, and sent to the server when the connection returns. The functional and technical requirements, the goal, the objectives, the scientific novelty and the practical significance of the project are formulated.

**Keywords:** online examination, proctoring, unstable Internet, local-first, hash chain, IndexedDB, oral examination, Kazakhstan.

The explanatory note contains §PG pages, §TABLES tables, §FIGURES figures, §REFS references and §APPS appendices.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```
