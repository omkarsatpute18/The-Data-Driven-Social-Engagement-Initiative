from pathlib import Path

import numpy as np
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import make_scorer, precision_score, recall_score, f1_score
from sklearn.model_selection import (
    StratifiedKFold,
    cross_validate,
    train_test_split,
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = ROOT / "data/processed/ml_features.csv"
REPORT_PATH = ROOT / "reports/cross_validation_comparison.csv"

df = pd.read_csv(DATA_PATH)

X = df.drop(columns=["video_id", "title", "viral"])
y = df["viral"]

# Reproduce the existing train/test split.
# Cross-validation uses only the training partition.

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y,
)

categorical_features = ["topic", "publish_day"]

numeric_features = [
    "publish_hour",
    "publish_day_num",
    "is_weekend",
    "title_length",
    "title_word_count",
    "question_mark_count",
    "exclamation_mark_count",
    "digit_count",
    "uppercase_count",
    "has_question",
    "has_exclamation",
    "has_number",
]


def build_preprocessor():
    return ColumnTransformer([
        (
            "numeric",
            SimpleImputer(strategy="median"),
            numeric_features,
        ),
        (
            "categorical",
            Pipeline([
                (
                    "imputer",
                    SimpleImputer(strategy="most_frequent"),
                ),
                (
                    "encoder",
                    OneHotEncoder(
                        handle_unknown="ignore",
                        sparse_output=False,
                    ),
                ),
            ]),
            categorical_features,
        ),
    ])


models = {
    "Logistic Regression": Pipeline([
        ("preprocessor", build_preprocessor()),
        ("scaler", StandardScaler()),
        (
            "model",
            LogisticRegression(
                max_iter=2000,
                class_weight="balanced",
                random_state=42,
            ),
        ),
    ]),

    "Random Forest": Pipeline([
        ("preprocessor", build_preprocessor()),
        (
            "model",
            RandomForestClassifier(
                n_estimators=300,
                max_depth=8,
                min_samples_leaf=3,
                class_weight="balanced",
                random_state=42,
                n_jobs=-1,
            ),
        ),
    ]),
}


cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42,
)

scoring = {
    "Accuracy": "accuracy",
    "Precision": make_scorer(
        precision_score, zero_division=0
    ),
    "Recall": make_scorer(
        recall_score, zero_division=0
    ),
    "F1": make_scorer(
        f1_score, zero_division=0
    ),
    "ROC-AUC": "roc_auc",
    "PR-AUC": "average_precision",
}


print("=" * 60)
print("LEAKAGE-SAFE CROSS-VALIDATION")
print("=" * 60)

print("Training records:", len(X_train))
print("Reserved test records:", len(X_test))

print("\nTraining class distribution:")
print(y_train.value_counts())


comparison = []

for name, model in models.items():

    results = cross_validate(
        model,
        X_train,
        y_train,
        cv=cv,
        scoring=scoring,
        n_jobs=1,
        error_score="raise",
    )

    row = {"Model": name}

    print(f"\n========== {name} ==========")

    for metric in scoring:

        values = results[f"test_{metric}"]

        mean = float(np.mean(values))
        std = float(np.std(values))

        row[f"{metric} Mean"] = mean
        row[f"{metric} Std"] = std

        print(f"{metric:10s}: {mean:.4f} +/- {std:.4f}")

    comparison.append(row)


comparison_df = pd.DataFrame(comparison)

REPORT_PATH.parent.mkdir(
    parents=True,
    exist_ok=True,
)

comparison_df.to_csv(
    REPORT_PATH,
    index=False,
)

print("\n========== MODEL COMPARISON ==========")
print(comparison_df.to_string(index=False))

print("\nReport saved to:", REPORT_PATH)
print("Cross-validation completed successfully.")