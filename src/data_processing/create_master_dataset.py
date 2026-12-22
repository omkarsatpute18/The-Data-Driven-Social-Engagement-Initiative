from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[2]

INPUT_PATH = (
    ROOT / "data/raw/youtube/youtube_combined.csv"
)

OUTPUT_PATH = (
    ROOT / "data/processed/master_video_dataset.csv"
)


# Load combined raw data

df = pd.read_csv(INPUT_PATH)

print("Original dataset shape:", df.shape)


# Validate expected columns

required_columns = [
    "topic",
    "video_id",
    "title",
    "published_at",
    "channel_title",
    "views",
    "likes",
    "comments_count",
]

missing_columns = set(required_columns) - set(df.columns)

if missing_columns:

    raise ValueError(
        f"Missing columns: {sorted(missing_columns)}"
    )


# Remove duplicate video identifiers

master = (
    df[required_columns]
    .drop_duplicates(
        subset=["video_id"],
        keep="first",
    )
    .reset_index(drop=True)
)


# Validate data

# Normalize timestamps to the existing UTC format

master["published_at"] = pd.to_datetime(
    master["published_at"],
    format="mixed",
    utc=True,
    errors="raise",
).map(lambda value: value.isoformat(sep=" "))


# Validate data

assert master["video_id"].is_unique

assert not master.empty

assert not master.isna().any().any()

for column in ["views", "likes", "comments_count"]:

    assert (master[column] >= 0).all()


# Verify compatibility with the previous dataset
# before overwriting it.

if OUTPUT_PATH.exists():

    previous = pd.read_csv(OUTPUT_PATH)

    previous = previous.sort_values(
        "video_id"
    ).reset_index(drop=True)

    candidate = master.sort_values(
        "video_id"
    ).reset_index(drop=True)

    try:

        pd.testing.assert_frame_equal(
            previous,
            candidate,
            check_dtype=False,
            check_like=True,
        )

        print("Previous dataset compatibility: PASSED")

    except AssertionError:

        raise ValueError(
            "Regenerated data differs from the existing "
            "master dataset. Original file preserved."
        )


# Export master dataset

OUTPUT_PATH.parent.mkdir(
    parents=True,
    exist_ok=True,
)

master.to_csv(
    OUTPUT_PATH,
    index=False
)

print("\n========== MASTER DATASET COMPLETE ==========")

print("Original records:", len(df))

print("Unique videos:", len(master))

print("Duplicates removed:", len(df) - len(master))

print("Final dataset shape:", master.shape)

print("Saved to:", OUTPUT_PATH)