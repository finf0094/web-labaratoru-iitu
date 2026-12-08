# 5. Conclusion

This work turned two secondary datasets of the diploma project into twelve non-standard visuals and eleven UML diagrams.

**RQ1 (literature).** The literature on online exams grows fast — 272 of the 513 cleaned records appeared in 2025–2026 (Figure 10). It comes mainly from India, the USA and Indonesia, while Kazakhstan has only 6 records (Figure 8). The concept network (Figure 9) and the treemap (Figure 12) show the same thing in two different ways: the field is built around proctoring and cheating detection, while connectivity (82 records) and record integrity (21 records) stay on the edge; only 5 of the 43 reviewed studies let an exam continue without the network, while 16 only describe connectivity as a barrier. Newer papers have fewer citations (ρ = −0.56, Figure 4), so citations cannot be the main measure of quality in such a young field.

**RQ2 (performance).** The colour-coded comparison (Figure 5) shows that none of the ten analogues combines work in the browser, work without the network, proctoring, oral exams and tamper detection. The dumbbell chart (Figure 6) shows that confirmed answers were never lost and arrived within 0.3 s after the network returned; the only long delays (10–19 s) were caused by the back-off timer when the server itself was unreachable. The limitation is also visible in the data: an answer that is still being written when the page reloads can be lost (S7).

**RQ3 (design).** The UML diagrams (Figures 13–23) describe the platform from different sides — users, data, modules, servers, the sync and verification algorithms, states and time — and link the design directly to the experiment (the timing diagram of scenario S3).

The choice of form mattered: the map made the regional gap obvious, the network made the topic gap obvious, and the journey map explained the human reason behind the technical design. All data, scripts, the interactive dashboard and the PlantUML sources are stored with the report, so every figure can be checked and rebuilt.
