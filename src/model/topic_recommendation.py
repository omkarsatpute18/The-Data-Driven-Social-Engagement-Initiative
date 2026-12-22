from pathlib import Path

import pandas as pd
import numpy as np


# ============================================================
# CONFIGURATION
# ============================================================

ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = ROOT / "data" / "processed"

NLP_PATH = DATA_DIR / "video_nlp_dataset.csv"

PREDICTION_PATH = DATA_DIR / "viral_predictions.csv"

OUTPUT_PATH = DATA_DIR / "topic_performance.csv"


# ============================================================
# LOAD DATASETS
# ============================================================

nlp = pd.read_csv(NLP_PATH)

predictions = pd.read_csv(PREDICTION_PATH)

print("NLP dataset shape:", nlp.shape)

print("Prediction dataset shape:", predictions.shape)


# ============================================================
# VALIDATE VIDEO IDENTIFIERS
# ============================================================

if nlp["video_id"].duplicated().any():
    raise ValueError("Duplicate video IDs in NLP dataset")

if predictions["video_id"].duplicated().any():
    raise ValueError("Duplicate video IDs in prediction dataset")

if set(nlp["video_id"]) != set(predictions["video_id"]):
    raise ValueError("Video identifiers do not match")


# ============================================================
# MERGE DATASETS
# ============================================================

df = nlp.merge(
    predictions[
        [
            "video_id",
            "viral",
            "viral_probability",
            "viral_potential",
        ]
    ],
    on="video_id",
    how="inner",
    validate="one_to_one",
)

df["high_potential"] = (
    df["viral_potential"]
    .astype(str)
    .str.lower()
    .eq("high")
    .astype(int)
)


# ============================================================
# TOPIC-LEVEL HISTORICAL STATISTICS
# ============================================================

topic_performance = (
    df.groupby("topic")
    .agg(
        videos=("video_id", "count"),
        average_views=("views", "mean"),
        median_views=("views", "median"),
        average_engagement=("engagement_rate", "mean"),
        average_sentiment=("average_sentiment", "mean"),
        average_relatability=("relatability_rate", "mean"),
        average_problem_awareness=(
            "problem_awareness_rate", "mean"
        ),
        viral_count=("viral", "sum"),
        average_ml_probability=("viral_probability", "mean"),
        high_potential_count=("high_potential", "sum"),
    )
    .reset_index()
)

topic_performance["viral_rate"] = (
    topic_performance["viral_count"]
    / topic_performance["videos"]
)


# ============================================================
# SCORE NORMALIZATION
# ============================================================

def normalize(series):

    series = pd.to_numeric(
        series,
        errors="raise"
    ).astype(float)

    if not np.isfinite(series).all():
        raise ValueError("Non-finite values found")

    minimum = series.min()
    maximum = series.max()

    if maximum == minimum:
        return pd.Series(
            0.0,
            index=series.index,
        )

    return (series - minimum) / (maximum - minimum)


topic_performance["views_score"] = normalize(
    topic_performance["median_views"]
)

topic_performance["viral_score"] = normalize(
    topic_performance["viral_rate"]
)

topic_performance["relatability_score"] = normalize(
    topic_performance["average_relatability"]
)

topic_performance["problem_awareness_score"] = normalize(
    topic_performance["average_problem_awareness"]
)

topic_performance["ml_score"] = normalize(
    topic_performance["average_ml_probability"]
)


# ============================================================
# DOCUMENTED HISTORICAL COMPOSITE SCORE
# ============================================================

topic_performance["recommendation_score"] = (
    0.30 * topic_performance["views_score"]
    + 0.25 * topic_performance["viral_score"]
    + 0.20 * topic_performance["ml_score"]
    + 0.15 * topic_performance["relatability_score"]
    + 0.10 * topic_performance["problem_awareness_score"]
)


# ============================================================
# PRESERVE EXISTING OUTPUT STRUCTURE
# ============================================================

columns = [
    "topic",
    "videos",
    "average_views",
    "median_views",
    "average_engagement",
    "average_sentiment",
    "average_relatability",
    "average_problem_awareness",
    "viral_count",
    "viral_rate",
    "average_ml_probability",
    "high_potential_count",
    "views_score",
    "viral_score",
    "relatability_score",
    "problem_awareness_score",
    "ml_score",
    "recommendation_score",
]

topic_performance = (
    topic_performance[columns]
    .sort_values("recommendation_score", ascending=False)
    .reset_index(drop=True)
)


# ============================================================
# CHECK COMPATIBILITY WITH PREVIOUS OUTPUT
# ============================================================

if OUTPUT_PATH.exists():

    previous = pd.read_csv(OUTPUT_PATH)

    if set(previous["topic"]) == set(topic_performance["topic"]):

        old = previous.set_index("topic").sort_index()

        new = topic_performance.set_index("topic").sort_index()

        difference = (
            old["recommendation_score"]
            - new["recommendation_score"]
        ).abs().max()

        print("Maximum previous score difference:", difference)


# ============================================================
# FINAL VALIDATION
# ============================================================

assert topic_performance["videos"].sum() == len(df)

assert topic_performance["viral_rate"].between(0, 1).all()

assert topic_performance["recommendation_score"].between(
    0, 1
).all()

assert not topic_performance.isna().any().any()


# ============================================================
# SAVE RESULTS
# ============================================================

topic_performance.to_csv(
    OUTPUT_PATH,
    index=False,
)

print("\n========== TOPIC ANALYSIS COMPLETE ==========")

print("Videos processed:", len(df))

print("Topics processed:", len(topic_performance))

print("Output shape:", topic_performance.shape)

print("Output saved to:", OUTPUT_PATH)

print("Topic recommendation pipeline completed successfully.")