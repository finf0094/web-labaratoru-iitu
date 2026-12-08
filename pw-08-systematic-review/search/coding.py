"""Data extraction (coding) of the 43 included studies, done by the reviewer from titles+abstracts.

Fields: theme (T1–T4, see below), design, evaluation evidence, offline (does the system keep the
exam going without network?), integrity (mechanism protecting exam records), country (first author
affiliation as given by OpenAlex; "n/r" if not reported). Writes extraction.json and extraction.csv.

T1 Connectivity as a barrier (empirical studies of exams under real networks)
T2 Reducing network dependence of proctoring (lightweight / on-device / non-video monitoring)
T3 Exam continuity without network (offline delivery, deferred synchronisation, disconnect handling)
T4 Tamper-evidence of exam records (hash-chained logs, blockchain ledgers, audit trails)
"""
import csv
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
# title prefix -> (short id, theme, design, evaluation, offline, integrity mechanism)
C = {
 "Smart Proctor": ("Rajesh 2025", "T2", "System design", "Not reported in abstract", "No", "—"),
 "Online Exam Proctoring: A Comprehensive": ("Beevi 2025", "T2", "Narrative review", "Review", "Discussed", "—"),
 "EXPERIENCES OF CONDUCTING": ("Felsinger 2023", "T1", "Case study", "Survey of examinees", "No", "—"),
 "Artificial Intelligence-Enabled Online Exam": ("Al-Hoqani 2025", "T1", "Systematic review (23 studies)", "Review", "Gap noted", "—"),
 "Tertiary student attitudes": ("James 2016", "T1", "Field trial", "Uptake and survey (n=125→29)", "No", "—"),
 "Experience with Language Online Exam": ("Badiyani 2017", "T1", "Survey", "Survey of examinees", "No", "—"),
 "Unpacking the Challenges": ("Eshun 2025", "T1", "Qualitative case study", "Interviews (n=20)", "No", "—"),
 "A Horizontally Scalable WebSocket": ("Nugroho 2025", "T3", "System design", "Cost comparison", "No (detects disconnects)", "—"),
 "Virtualization methods": ("Natawiguna 2016", "T2", "System design", "Lab experiment", "No", "Sandbox isolation"),
 "Design and Implementation of a Web-Based Online Exam": ("Davis 2025", "T3", "System design", "Pilot (n=4)", "No (answers saved server-side)", "Server logs"),
 "ExamGuard": ("Alnasser 2026", "T2", "System design", "Accuracy claim, no protocol", "No", "Server-side logs"),
 "Challenges in Implementing Online Examination": ("Yasmin 2024", "T1", "Survey", "Survey of teachers (n=116)", "No", "—"),
 "Distance Online Exams in Rural India": ("Tandel 2025", "T1", "Survey", "Survey of students (n=858)", "No", "—"),
 "Medical Students’ Perspectives": ("Meulmeester 2021", "T1", "Survey", "Questionnaire", "No", "—"),
 "Proctoring Test: An Attempt": ("Azzman 2021", "T1", "Case study", "Instructor observation", "No", "Recorded sessions"),
 "Insight into the challenges": ("Chand 2024", "T1", "Case study", "Institutional report", "No", "—"),
 "Secure Remote (Home) Electronic Exam": ("Keyamo 2024", "T3", "Model proposal", "None", "Yes (SOCAM model)", "Continuous authentication"),
 "Navigating the Transition to Remote": ("Ali 2025", "T1", "Observational study", "Completion rate, survey (n>800)", "No", "—"),
 "Trust: A Web-Based Examination": ("Baiasy 2026", "T2", "System design", "Functional tests", "No", "Server-side verdicts"),
 "Implementing Quilgo": ("Azzahro 2025", "T1", "Qualitative case study", "Observation, interviews", "No", "—"),
 "Medical Student’s Performance and Satisfaction": ("Hashmi 2020", "T1", "Cross-sectional study", "Scores and survey (n=88)", "No", "—"),
 "Assessing User Experience of a Secure Mobile": ("Setiaji 2020", "T2", "System design", "UX questionnaire (UEQ+)", "No", "Activity recording"),
 "Analisis Deteksi Kecurangan": ("Pane 2026", "T2", "System design", "Expert agreement", "No", "Browser event log"),
 "Watchfull-Eyes": ("Manjula 2025", "T2", "System design", "Field test (50 sessions)", "Local deployment", "—"),
 "Conformance Architecture for Network-Isolated": ("Mammadov 2026", "T3", "Protocol / reference architecture", "None (specification)", "Yes (sealed packages, deferred upload)", "Tamper-evident transcript"),
 "Online assessment in undergraduate medical education": ("Fatima 2021", "T1", "Cross-sectional study", "Pilots, feedback (n=200)", "No", "Lockdown browser"),
 "EduChainSentinel": ("Patil 2025", "T4", "System design", "Detection accuracy", "No", "Blockchain event log"),
 "Desktop Based Edge AI": ("Maheshkumar 2026", "T2", "System design", "Not reported in abstract", "Partly (edge processing)", "—"),
 "DEVELOPMENT OF AI-POWERED PROCTORING": ("Yusuf 2026", "T2", "System design", "Functional tests", "Partly (local SQLite)", "Audit log"),
 "CryptoProctor: Secure and Transparent": ("Shiva 2026", "T4", "System design", "None", "No", "Blockchain + IPFS"),
 "Secure Proctoring of Contactless": ("Yaghi 2022", "T3", "System design", "Functional tests", "No (disconnect = cheating signal)", "App-switch log"),
 "Under surveillance": ("Harerimana 2026", "T1", "Scoping review (6 studies)", "Review", "No", "—"),
 "An Open-Source Online Examination System": ("Muzaffar 2024", "T2", "System design", "Experiment (n=16)", "No", "Keystroke/app logs"),
 "Evaluating integrity and governance": ("Sakhipov 2026", "T4", "Controlled experiment", "160 sessions, CG vs EG", "No", "Blockchain evidence ledger"),
 "ExamWatch": ("Tamayo 2026", "T4", "System design", "Not reported in abstract", "No", "Verifiable activity records"),
 "Defending AI-Assisted Assessments": ("Mishra 2026", "T4", "System design", "Simulation (500 sessions)", "No", "Blockchain audit log"),
 "Enhancing Online Exam Outcome Dependability": ("Swetha 2025", "T4", "System design", "Not reported in abstract", "No", "Blockchain, ZKP, ECDSA"),
 "Blockchain-Powered Trust Framework": ("Chandravathi 2025", "T4", "System design", "Synthetic scenarios (n=50)", "No", "Private Ethereum"),
 "Designing a Log Lifecycle System": ("Elza 2025", "T4", "System design", "Controlled setup", "No", "SHA-256/MD5 hashed logs"),
 "Education Value Chain Model": ("Meyliana 2020", "T4", "Process model (UCD)", "None", "No", "Blockchain records"),
 "CheatLock AI": ("Rajas 2026", "T2", "System design", "Not reported in abstract", "No", "Encrypted telemetry"),
 "Blockchain-Enabled Audit Infrastructure": ("Evoh 2026", "T4", "System design", "None (design)", "No", "Smart-contract fraud log"),
 "Perspectives on Online Assessment": ("Ntshingila 2025", "T1", "Qualitative study", "Interviews", "No", "—"),
}


def level(e):
    e = e.lower()
    if e.startswith("review"):
        return "Review"
    if e.startswith("none") or "not reported" in e:
        return "No evaluation reported"
    if any(k in e for k in ("survey", "interview", "questionnaire", "observation", "report", "feedback", "uptake", "completion")):
        return "Survey / qualitative"
    if any(k in e for k in ("pilot", "functional", "ux", "expert", "accuracy", "cost")):
        return "Functional test / pilot"
    return "Controlled experiment / simulation"


def main():
    res = json.loads((HERE / "screening_result.json").read_text())
    rows = []
    for r in res["included"]:
        key = next(k for k in C if r["title"].lower().startswith(k.lower()))
        sid, theme, design, ev, off, integ = C[key]
        rows.append({"id": sid, "year": r["year"], "title": r["title"], "venue": r["venue"], "doi": r["doi"],
                     "country": ",".join(r["country_codes"]) or "n/r", "theme": theme, "design": design,
                     "evaluation": ev, "evidence": level(ev), "offline": off, "integrity": integ,
                     "authors": r["authors"], "cited_by": r["cited_by"], "source": r["source"]})
    assert len(rows) == len(C) == len(res["included"]), (len(rows), len(C))
    rows.sort(key=lambda x: (x["theme"], x["year"], x["id"]))
    (HERE / "extraction.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1))
    with open(HERE / "extraction.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=[k for k in rows[0] if k != "authors"], extrasaction="ignore")
        w.writeheader(); w.writerows(rows)
    from collections import Counter
    print(Counter(r["theme"] for r in rows), Counter(r["evidence"] for r in rows))


if __name__ == "__main__":
    main()
