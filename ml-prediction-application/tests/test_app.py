"""Automatic tests: the saved model, the validation rules and the real Streamlit app.

Run from the project folder:  python3 -m unittest discover tests
The five cases of the test table in REPORT.md are TABLE_CASES below.
"""
import unittest
from pathlib import Path

import pandas as pd
from streamlit.testing.v1 import AppTest

from predictor import FEATURES, load_model, predict, validate_input

HERE = Path(__file__).resolve().parent.parent

GOOD = dict(study_hours=18, attendance=88, previous_gpa=3.35, sleep_hours=7.5,
            assignments_done=9, part_time_job="No")

# (name, input, expected class or None if the input must be rejected)
TABLE_CASES = [
    ("1 typical strong student", GOOD, "Pass"),
    ("2 weak student", dict(study_hours=4, attendance=52, previous_gpa=2.10, sleep_hours=5.0,
                            assignments_done=3, part_time_job="Yes"), "Fail"),
    ("3 hard-working, low GPA, job", dict(study_hours=25, attendance=95, previous_gpa=2.30,
                                         sleep_hours=7.0, assignments_done=10,
                                         part_time_job="Yes"), "Pass"),
    ("4 boundary values", dict(study_hours=0, attendance=100, previous_gpa=4.00, sleep_hours=8.0,
                               assignments_done=10, part_time_job="No"), "Fail"),
    ("5 invalid ranges", dict(study_hours=-5, attendance=120, previous_gpa=4.50, sleep_hours=7.0,
                              assignments_done=7, part_time_job="No"), None),
    ("6 invalid combination", dict(study_hours=70, attendance=90, previous_gpa=3.00,
                                   sleep_hours=15.0, assignments_done=11,
                                   part_time_job="No"), None),
]


class SavedModelTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = load_model()

    def test_model_expects_training_features(self):
        self.assertEqual(list(self.model.feature_names_in_), FEATURES)
        self.assertEqual(list(self.model.classes_), ["Fail", "Pass"])

    def test_new_observation_is_not_in_dataset(self):
        df = pd.read_csv(HERE / "dataset.csv")
        self.assertTrue(df[FEATURES].merge(pd.DataFrame([GOOD]), how="inner").empty)
        self.assertGreaterEqual(len(df), 50)

    def test_table_cases(self):
        for name, values, expected in TABLE_CASES:
            with self.subTest(name):
                errors = validate_input(values)
                if expected is None:
                    self.assertTrue(errors)
                else:
                    self.assertEqual(errors, [])
                    self.assertEqual(predict(self.model, values)[0], expected)


class ValidationTest(unittest.TestCase):
    def check(self, message, **changes):
        errors = validate_input({**GOOD, **changes})
        self.assertTrue(any(message in e for e in errors), errors)

    def test_valid_input_has_no_errors(self):
        self.assertEqual(validate_input(GOOD), [])

    def test_attendance_range(self):
        self.check("Attendance must be between 0 and 100", attendance=101)
        self.check("Attendance must be between 0 and 100", attendance=-1)
        self.assertEqual(validate_input({**GOOD, "attendance": 100}), [])

    def test_gpa_range(self):
        self.check("GPA must be between 0.00 and 4.00", previous_gpa=4.01)
        self.assertEqual(validate_input({**GOOD, "previous_gpa": 0}), [])

    def test_study_hours(self):
        self.check("cannot be negative", study_hours=-1)
        self.check("more than 80", study_hours=81)

    def test_sleep(self):
        self.check("Sleep must be more than 0", sleep_hours=0)
        self.check("Sleep must be more than 0", sleep_hours=25)

    def test_assignments(self):
        self.check("whole number from 0 to 10", assignments_done=11)
        self.check("whole number from 0 to 10", assignments_done=7.5)

    def test_day_has_24_hours(self):
        self.check("more than 24 hours", study_hours=70, sleep_hours=15)

    def test_empty_field(self):
        self.check("this field is required", attendance=None)

    def test_unknown_category(self):
        self.check('"Yes" or "No"', part_time_job="Maybe")


class StreamlitAppTest(unittest.TestCase):
    """Fills in the real app.py form and presses Predict, like a user."""

    def run_app(self, values):
        at = AppTest.from_file(str(HERE / "app.py"), default_timeout=60).run()
        for name, value in values.items():
            if name == "part_time_job":
                at.selectbox(key=name).set_value(value)
            else:
                at.number_input(key=name).set_value(value)
        at.button[0].click().run()
        self.assertFalse(at.exception)
        return at

    def test_title_and_button(self):
        at = AppTest.from_file(str(HERE / "app.py"), default_timeout=60).run()
        self.assertIn("Student Exam Result Predictor", at.title[0].value)
        self.assertEqual(at.button[0].label, "Predict")

    def test_table_cases_in_app(self):
        for name, values, expected in TABLE_CASES:
            with self.subTest(name):
                at = self.run_app(values)
                if expected is None:
                    self.assertEqual(len(at.error), 1)
                    self.assertIn("no prediction was made", at.error[0].value)
                    self.assertEqual(len(at.success) + len(at.warning), 0)
                else:
                    shown = [m.value for m in list(at.success) + list(at.warning)]
                    self.assertEqual(len(shown), 1)
                    self.assertIn(f"Prediction: **{expected.upper()}**", shown[0])


if __name__ == "__main__":
    unittest.main()
