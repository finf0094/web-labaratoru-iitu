"""Input validation and prediction for the Student Exam Result Predictor.

Kept apart from the Streamlit interface (app.py) so that the same code is used by the
app and by the automatic tests. The prediction always comes from the saved model.pkl;
there are no hand-written decision rules here.
"""
import json
from pathlib import Path

import joblib
import pandas as pd

HERE = Path(__file__).resolve().parent
MODEL_PATH = HERE / "model.pkl"
INFO_PATH = HERE / "model_info.json"

# Same names and order as during training (see training.ipynb).
FEATURES = ["study_hours", "attendance", "previous_gpa", "sleep_hours",
            "assignments_done", "part_time_job"]
JOB_OPTIONS = ["No", "Yes"]
ASSIGNMENTS_TOTAL = 10

LABELS = {
    "study_hours": "Self-study hours per week",
    "attendance": "Attendance, %",
    "previous_gpa": "GPA of the previous semester (0–4)",
    "sleep_hours": "Average sleep per night, hours",
    "assignments_done": f"Assignments submitted (out of {ASSIGNMENTS_TOTAL})",
    "part_time_job": "Has a part-time job",
}


def load_model(path=MODEL_PATH):
    return joblib.load(path)


def load_info(path=INFO_PATH):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def validate_input(values):
    """Returns a list of error messages; an empty list means the input is valid.

    Rules (an ML model returns an answer even for impossible input, so it is checked first):
      1. every field is filled in;
      2. attendance is a percentage: 0–100;
      3. GPA is on the 4-point scale: 0.00–4.00;
      4. study hours cannot be negative and cannot exceed 80 per week;
      5. sleep is more than 0 and at most 24 hours per night;
      6. submitted assignments is a whole number from 0 to 10;
      7. daily study time plus sleep cannot exceed the 24 hours of a day;
      8. part-time job is "Yes" or "No".
    """
    errors = []
    for name in FEATURES:
        if values.get(name) is None:
            errors.append(f"{LABELS[name]}: this field is required.")
    if errors:
        return errors

    study = values["study_hours"]
    attendance = values["attendance"]
    gpa = values["previous_gpa"]
    sleep = values["sleep_hours"]
    done = values["assignments_done"]

    if not 0 <= attendance <= 100:
        errors.append("Attendance must be between 0 and 100 %.")
    if not 0 <= gpa <= 4:
        errors.append("GPA must be between 0.00 and 4.00.")
    if study < 0:
        errors.append("Study hours cannot be negative.")
    elif study > 80:
        errors.append("Study hours cannot be more than 80 per week.")
    if not 0 < sleep <= 24:
        errors.append("Sleep must be more than 0 and at most 24 hours per night.")
    if done != int(done) or not 0 <= done <= ASSIGNMENTS_TOTAL:
        errors.append(f"Submitted assignments must be a whole number from 0 to {ASSIGNMENTS_TOTAL}.")
    if study >= 0 and 0 < sleep <= 24 and study / 7 + sleep > 24:
        errors.append(f"Study time per day ({study / 7:.1f} h) plus sleep ({sleep:g} h) "
                      "is more than 24 hours.")
    if values["part_time_job"] not in JOB_OPTIONS:
        errors.append('Part-time job must be "Yes" or "No".')
    return errors


def out_of_range_warnings(values, info):
    """Valid but unusual values: outside the range the model saw in training."""
    warnings = []
    for name, (low, high) in info["training_ranges"].items():
        v = values[name]
        if v < low or v > high:
            warnings.append(f"{LABELS[name]} = {v:g} is outside the training range "
                            f"({low:g}–{high:g}); the prediction is less reliable.")
    return warnings


def make_record(values):
    """One-row DataFrame with exactly the training feature names and types."""
    return pd.DataFrame([{
        "study_hours": int(values["study_hours"]),
        "attendance": int(round(values["attendance"])),
        "previous_gpa": float(values["previous_gpa"]),
        "sleep_hours": float(values["sleep_hours"]),
        "assignments_done": int(values["assignments_done"]),
        "part_time_job": values["part_time_job"],
    }], columns=FEATURES)


def predict(model, values):
    """Returns (predicted class, decision value). Positive decision value means Pass."""
    record = make_record(values)
    label = model.predict(record)[0]
    score = float(model.decision_function(record)[0]) if hasattr(model, "decision_function") else None
    return label, score


def describe_confidence(score):
    if score is None:
        return ""
    strength = abs(score)
    if strength < 0.5:
        return "borderline case (close to the decision boundary)"
    if strength < 1.0:
        return "moderate confidence"
    return "clear case (far from the decision boundary)"
