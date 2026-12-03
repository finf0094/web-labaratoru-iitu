"""Writes training.ipynb from the cells below (run it, then execute the notebook with
`jupyter nbconvert --to notebook --execute --inplace training.ipynb`)."""
from pathlib import Path

import nbformat as nbf

md, code = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell
cells = [
    md("# Student Exam Result Prediction — training and evaluation\n\n"
       "**Task type:** binary classification (`Pass` / `Fail`).\n\n"
       "This notebook loads `dataset.csv`, trains several models with the same preprocessing, "
       "compares them, selects the final model by evaluation results, saves it to `model.pkl` "
       "and checks the saved file on a new observation."),
    md("## 1. Load the dataset"),
    code("import joblib\n"
         "import numpy as np\n"
         "import pandas as pd\n"
         "from sklearn.compose import ColumnTransformer\n"
         "from sklearn.ensemble import RandomForestClassifier\n"
         "from sklearn.inspection import permutation_importance\n"
         "from sklearn.linear_model import LogisticRegression\n"
         "from sklearn.metrics import classification_report, confusion_matrix\n"
         "from sklearn.model_selection import (RepeatedStratifiedKFold, StratifiedKFold,\n"
         "                                     cross_val_predict, cross_validate)\n"
         "from sklearn.neighbors import KNeighborsClassifier\n"
         "from sklearn.pipeline import Pipeline\n"
         "from sklearn.preprocessing import OneHotEncoder, StandardScaler\n"
         "from sklearn.svm import SVC\n"
         "from sklearn.tree import DecisionTreeClassifier\n\n"
         "RANDOM_STATE = 42\n"
         "df = pd.read_csv('dataset.csv')\n"
         "print(df.shape)\n"
         "df.head()"),
    code("df.info()"),
    code("df.describe().round(2)"),
    code("df['final_result'].value_counts()"),
    md("## 2. Features and target\n\n"
       "`student_id` is only an identifier and is not used. Five numerical features and one "
       "categorical feature are used. The target is `final_result`."),
    code("NUMERIC = ['study_hours', 'attendance', 'previous_gpa', 'sleep_hours', 'assignments_done']\n"
         "CATEGORICAL = ['part_time_job']\n"
         "FEATURES = NUMERIC + CATEGORICAL\n"
         "TARGET = 'final_result'\n\n"
         "X = df[FEATURES]\n"
         "y = df[TARGET]\n"
         "print('missing values:', int(X.isna().sum().sum()))\n"
         "X.dtypes"),
    md("## 3. Preprocessing inside a Pipeline\n\n"
       "Numerical features are scaled with `StandardScaler`, the categorical feature is one-hot "
       "encoded. The preprocessing is part of each model's `Pipeline`, so exactly the same "
       "transformation is applied to the training data and to any new input in the application."),
    code("def make_preprocessor():\n"
         "    return ColumnTransformer([\n"
         "        ('num', StandardScaler(), NUMERIC),\n"
         "        ('cat', OneHotEncoder(handle_unknown='ignore'), CATEGORICAL),\n"
         "    ])\n\n"
         "MODELS = {\n"
         "    'Logistic Regression': LogisticRegression(max_iter=1000),\n"
         "    'Decision Tree': DecisionTreeClassifier(max_depth=3, random_state=RANDOM_STATE),\n"
         "    'Random Forest': RandomForestClassifier(n_estimators=200, max_depth=4, random_state=RANDOM_STATE),\n"
         "    'K-Nearest Neighbors': KNeighborsClassifier(n_neighbors=5),\n"
         "    'SVM (RBF)': SVC(kernel='rbf'),\n"
         "}\n\n"
         "def make_pipeline(estimator):\n"
         "    return Pipeline([('preprocess', make_preprocessor()), ('model', estimator)])"),
    md("## 4. Evaluation protocol\n\n"
       "With only 60 records a single 75/25 split leaves 15 test rows, and one wrongly "
       "classified student changes the test F1 by about 0.07. Therefore every model is evaluated "
       "with **repeated stratified 5-fold cross-validation (5 folds x 10 repeats = 50 train/test "
       "runs)** on the whole dataset. In each run the model is trained on 48 records and tested on "
       "12 records it has not seen; the scores are averaged.\n\n"
       "**Main selection metric:** F1-score (macro average over `Pass` and `Fail`). It balances "
       "precision and recall and is fair to both classes, which is important because the classes "
       "are not equal (34 Fail / 26 Pass). Accuracy, precision and recall are reported too."),
    code("cv = RepeatedStratifiedKFold(n_splits=5, n_repeats=10, random_state=RANDOM_STATE)\n"
         "SCORING = {\n"
         "    'f1_macro': 'f1_macro',\n"
         "    'accuracy': 'accuracy',\n"
         "    'precision_macro': 'precision_macro',\n"
         "    'recall_macro': 'recall_macro',\n"
         "}"),
    md("## 5. Train and evaluate all models"),
    code("rows = []\n"
         "for name, estimator in MODELS.items():\n"
         "    scores = cross_validate(make_pipeline(estimator), X, y, cv=cv, scoring=SCORING)\n"
         "    rows.append({\n"
         "        'model': name,\n"
         "        'F1 (macro)': scores['test_f1_macro'].mean(),\n"
         "        'F1 std': scores['test_f1_macro'].std(),\n"
         "        'Accuracy': scores['test_accuracy'].mean(),\n"
         "        'Precision': scores['test_precision_macro'].mean(),\n"
         "        'Recall': scores['test_recall_macro'].mean(),\n"
         "    })\n\n"
         "results = pd.DataFrame(rows).sort_values('F1 (macro)', ascending=False).reset_index(drop=True)\n"
         "results.round(3)"),
    code("import matplotlib.pyplot as plt\n\n"
         "fig, ax = plt.subplots(figsize=(7, 3.2))\n"
         "ax.barh(results['model'], results['F1 (macro)'], xerr=results['F1 std'],\n"
         "        capsize=4, color=['#2a7ab0'] + ['#9db8cc'] * (len(results) - 1))\n"
         "for i, v in enumerate(results['F1 (macro)']):\n"
         "    ax.text(0.02, i, f'{v:.3f}', va='center', color='white', fontweight='bold')\n"
         "ax.set_xlim(0, 1)\n"
         "ax.set_xlabel('F1 (macro): mean and std of 50 cross-validation runs')\n"
         "ax.set_title('Model comparison (selected model in dark blue)')\n"
         "ax.invert_yaxis()\n"
         "plt.tight_layout()\n"
         "plt.savefig('model_comparison.png', dpi=150)\n"
         "plt.show()"),
    md("## 6. Select the final model\n\n"
       "The model with the highest mean cross-validation F1-score is selected."),
    code("best = results.iloc[0]\n"
         "best_name = best['model']\n"
         "runner_up = results.iloc[1]\n"
         "print('Task: Classification (Pass / Fail)')\n"
         "print('Selected model:', best_name)\n"
         "print(f\"Main metric - F1 (macro), repeated 5-fold CV: {best['F1 (macro)']:.3f} +/- {best['F1 std']:.3f}\")\n"
         "print(f\"Accuracy: {best['Accuracy']:.3f}\")\n"
         "print(f\"Second best: {runner_up['model']} with F1 {runner_up['F1 (macro)']:.3f}\")"),
    md("Out-of-fold predictions of the selected model (every record is predicted by a model "
       "that did not see it during training):"),
    code("oof = cross_val_predict(make_pipeline(MODELS[best_name]), X, y,\n"
         "                        cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE))\n"
         "print(classification_report(y, oof))\n"
         "pd.DataFrame(confusion_matrix(y, oof, labels=['Fail', 'Pass']),\n"
         "             index=['true Fail', 'true Pass'], columns=['pred Fail', 'pred Pass'])"),
    md("Which features matter most for the selected model? Permutation importance shuffles one "
       "feature at a time and measures how much the F1-score drops (computed on the training "
       "data, so it is only indicative)."),
    code("pipe = make_pipeline(MODELS[best_name]).fit(X, y)\n"
         "imp = permutation_importance(pipe, X, y, scoring='f1_macro', n_repeats=30,\n"
         "                             random_state=RANDOM_STATE)\n"
         "pd.Series(imp.importances_mean, index=FEATURES).sort_values(ascending=False).round(3)\\\n"
         "  .to_frame('F1 drop when shuffled')"),
    md("## 7. Retrain the selected pipeline on all data and save it\n\n"
       "The selected configuration is refitted on all 60 records (more data for the final model) "
       "and saved together with its preprocessing as one `Pipeline` in `model.pkl`. "
       "The application only loads this file and never retrains the model."),
    code("final_model = make_pipeline(MODELS[best_name]).fit(X, y)\n"
         "joblib.dump(final_model, 'model.pkl')\n"
         "print('saved model.pkl')\n"
         "print('features expected:', list(final_model.feature_names_in_))\n"
         "print('classes:', list(final_model.classes_))"),
    md("A small `model_info.json` is saved next to the model. The application shows the model "
       "name and metric from it and uses the training ranges to warn when an input lies outside "
       "the values the model has seen."),
    code("import json\n"
         "info = {\n"
         "    'model_name': best_name,\n"
         "    'task': 'classification',\n"
         "    'target': TARGET,\n"
         "    'classes': list(final_model.classes_),\n"
         "    'main_metric': 'F1 (macro), repeated stratified 5-fold CV',\n"
         "    'f1_macro': round(float(best['F1 (macro)']), 3),\n"
         "    'f1_std': round(float(best['F1 std']), 3),\n"
         "    'accuracy': round(float(best['Accuracy']), 3),\n"
         "    'n_records': int(len(df)),\n"
         "    'features': FEATURES,\n"
         "    'training_ranges': {c: [float(df[c].min()), float(df[c].max())] for c in NUMERIC},\n"
         "}\n"
         "with open('model_info.json', 'w') as f:\n"
         "    json.dump(info, f, indent=2)\n"
         "info"),
    md("## 8. Load the saved file and test it on a genuinely new observation\n\n"
       "The record below was written by hand and is not in `dataset.csv`. Besides the class, "
       "the SVM returns a signed distance to its decision boundary (`decision_function`): "
       "a positive value means `Pass`, a negative value means `Fail`, and a value close to 0 "
       "means a borderline case."),
    code("model = joblib.load('model.pkl')\n"
         "new_data = pd.DataFrame([{\n"
         "    'study_hours': 18,\n"
         "    'attendance': 88,\n"
         "    'previous_gpa': 3.35,\n"
         "    'sleep_hours': 7.5,\n"
         "    'assignments_done': 9,\n"
         "    'part_time_job': 'No',\n"
         "}])\n"
         "is_new = df[FEATURES].merge(new_data, how='inner').empty\n"
         "print('record is absent from dataset.csv:', is_new)\n"
         "prediction = model.predict(new_data)[0]\n"
         "margin = model.decision_function(new_data)[0]\n"
         "print(f'prediction: {prediction}   decision value: {margin:+.2f}')"),
    code("# A second new record with a weak profile: the model should give a different answer\n"
         "weak = pd.DataFrame([{'study_hours': 4, 'attendance': 52, 'previous_gpa': 2.1,\n"
         "                      'sleep_hours': 5.0, 'assignments_done': 3, 'part_time_job': 'Yes'}])\n"
         "print('record is absent from dataset.csv:', df[FEATURES].merge(weak, how='inner').empty)\n"
         "print(f\"prediction: {model.predict(weak)[0]}   decision value: {model.decision_function(weak)[0]:+.2f}\")"),
    md("## 9. Conclusion of the notebook\n\n"
       "The saved pipeline loads correctly, accepts a new record with the same six input features "
       "and returns a class (`Pass` / `Fail`) and a decision value. It is used by `app.py`.\n\n"
       "**Limitation:** the dataset has only 60 records, so the metrics have a large spread "
       "between folds. The model is an educational prototype, not a reliable production system."),
]
nb = nbf.v4.new_notebook(cells=cells, metadata={
    "kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"},
    "language_info": {"name": "python"},
})
out = Path(__file__).resolve().parent.parent / "training.ipynb"
nbf.write(nb, out)
print("written", out.name)
