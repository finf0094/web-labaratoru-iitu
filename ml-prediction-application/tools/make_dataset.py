"""Re-creates dataset.csv: 60 student records with a Pass/Fail final exam result.

The records simulate a short student questionnaire (weekly study hours, attendance,
GPA, sleep, submitted assignments, part-time job). The result depends on these factors
plus random noise, so the classes overlap as in real data. The random seed is fixed, so
running the script again gives exactly the same file. The application never calls it.

Usage: python3 tools/make_dataset.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

N = 60
rng = np.random.default_rng(2402)

study_hours = np.clip(rng.normal(14, 6, N), 1, 35).round(0)
attendance = np.clip(rng.normal(78, 13, N), 35, 100).round(0)
previous_gpa = np.clip(rng.normal(2.9, 0.6, N), 1.2, 4.0).round(2)
sleep_hours = np.clip(rng.normal(6.8, 1.1, N), 4, 9.5).round(1)
assignments_done = np.clip(rng.normal(7.3, 2.0, N), 1, 10).round(0)
part_time_job = np.where(rng.random(N) < 0.35, "Yes", "No")

# Latent "readiness" score: more study, attendance, GPA and submitted work help;
# too little sleep and a part-time job hurt. Noise makes the classes overlap.
score = (
    0.10 * (study_hours - 14)
    + 0.05 * (attendance - 78)
    + 1.30 * (previous_gpa - 2.9)
    + 0.30 * (assignments_done - 7.3)
    - 0.45 * np.maximum(0, 6.5 - sleep_hours)
    - 0.60 * (part_time_job == "Yes")
    + 0.45
    + rng.normal(0, 0.75, N)
)
final_result = np.where(score > 0, "Pass", "Fail")

df = pd.DataFrame({
    "student_id": [f"S{i:03d}" for i in range(1, N + 1)],
    "study_hours": study_hours.astype(int),
    "attendance": attendance.astype(int),
    "previous_gpa": previous_gpa,
    "sleep_hours": sleep_hours,
    "assignments_done": assignments_done.astype(int),
    "part_time_job": part_time_job,
    "final_result": final_result,
})
out = Path(__file__).resolve().parent.parent / "dataset.csv"
df.to_csv(out, index=False)
print(f"saved {out.name}: {len(df)} rows")
print(df["final_result"].value_counts().to_string())
