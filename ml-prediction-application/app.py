"""Student Exam Result Predictor — Streamlit application.

Run:  streamlit run app.py
The trained pipeline (preprocessing + SVM) is loaded from model.pkl; it is not retrained.
"""
import streamlit as st

from predictor import (ASSIGNMENTS_TOTAL, JOB_OPTIONS, LABELS, describe_confidence, load_info,
                       load_model, make_record, out_of_range_warnings, predict, validate_input)

st.set_page_config(page_title="Student Exam Result Predictor", page_icon="🎓")


@st.cache_resource
def get_model():
    return load_model()


@st.cache_data
def get_info():
    return load_info()


model = get_model()
info = get_info()

st.title("🎓 Student Exam Result Predictor")
st.write("Enter a student's study habits and academic record to predict whether the student "
         "will **pass** or **fail** the final exam.")

with st.sidebar:
    st.header("About the model")
    st.markdown(
        f"- **Model:** {info['model_name']} in a scikit-learn Pipeline (scaling + one-hot encoding)\n"
        f"- **Task:** classification (Pass / Fail)\n"
        f"- **Selection metric:** F1 (macro) = **{info['f1_macro']:.2f}** ± {info['f1_std']:.2f}, "
        f"accuracy = {info['accuracy']:.2f} (repeated 5-fold cross-validation)\n"
        f"- **Training data:** {info['n_records']} student records (`dataset.csv`)"
    )
    st.caption("Educational prototype trained on a small dataset. "
               "Do not use it for real decisions about students.")

with st.form("student"):
    col1, col2 = st.columns(2)
    with col1:
        study_hours = st.number_input(LABELS["study_hours"], value=12, step=1, key="study_hours",
                                      help="Hours of self-study outside classes, 0–80.")
        attendance = st.number_input(LABELS["attendance"], value=80, step=1, key="attendance",
                                     help="Share of attended classes, 0–100.")
        previous_gpa = st.number_input(LABELS["previous_gpa"], value=3.00, step=0.05,
                                       format="%.2f", key="previous_gpa")
    with col2:
        sleep_hours = st.number_input(LABELS["sleep_hours"], value=7.0, step=0.5, format="%.1f",
                                      key="sleep_hours")
        assignments_done = st.number_input(LABELS["assignments_done"], value=7, step=1,
                                           key="assignments_done",
                                           help=f"Whole number from 0 to {ASSIGNMENTS_TOTAL}.")
        part_time_job = st.selectbox(LABELS["part_time_job"], JOB_OPTIONS, key="part_time_job")
    submitted = st.form_submit_button("Predict", type="primary", width="stretch")

if submitted:
    values = {
        "study_hours": study_hours,
        "attendance": attendance,
        "previous_gpa": previous_gpa,
        "sleep_hours": sleep_hours,
        "assignments_done": assignments_done,
        "part_time_job": part_time_job,
    }
    errors = validate_input(values)
    if errors:
        st.error("**The input is not valid, so no prediction was made:**\n\n"
                 + "\n".join(f"- {e}" for e in errors))
    else:
        label, score = predict(model, values)
        verdict = f"Prediction: **{label.upper()}**"
        if score is not None:
            verdict += f" — {describe_confidence(score)}, decision value {score:+.2f}"
        if label == "Pass":
            st.success(verdict, icon="✅")
            st.write("The model expects this student to pass the final exam.")
        else:
            st.warning(verdict, icon="⚠️")
            st.write("The model expects this student to fail the final exam: "
                     "the profile is similar to students who failed in the training data.")
        for w in out_of_range_warnings(values, info):
            st.info(w, icon="ℹ️")
        with st.expander("Record sent to the model"):
            st.dataframe(make_record(values), hide_index=True)
