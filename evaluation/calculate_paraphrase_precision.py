from pathlib import Path

import pandas as pd


RESULTS_DIR = (
    Path(__file__).resolve().parent / "results"
)

results = pd.read_csv(
    RESULTS_DIR / "paraphrased_results.csv"
)

reviews = pd.read_csv(
    RESULTS_DIR / "paraphrase_relevance_review.csv"
)

KEY_COLUMNS = [
    "original_query",
    "paraphrased_query",
    "title",
    "author"
]

# Проверка дали сите оценки имаат образложение
if reviews["reason"].fillna("").str.strip().eq("").any():
    raise ValueError("Some reviews are incomplete.")

# Проверка за дупликати
if reviews.duplicated(KEY_COLUMNS).any():
    raise ValueError("Duplicate reviews detected.")

# Проверка на оценките
if not reviews["relevant"].dropna().isin([0, 1]).all():
    raise ValueError("Invalid relevance labels.")

# Избор на оценетото парафразирано пребарување
query_pairs = reviews[
    ["original_query", "paraphrased_query"]
].drop_duplicates()

results = results.merge(
    query_pairs,
    on=["original_query", "paraphrased_query"],
    how="inner"
)

# Отстранување на претходните оценки
results = results.drop(
    columns=["relevant"],
    errors="ignore"
)

# Поврзување на препораките со новите оценки
merged = results.merge(
    reviews[KEY_COLUMNS + ["relevant", "reason"]],
    on=KEY_COLUMNS,
    how="left",
    validate="many_to_one",
    indicator=True
)

if merged["_merge"].ne("both").any():
    raise ValueError("Missing relevance reviews.")

if len(merged) != 15 or merged["model"].nunique() != 3:
    raise ValueError("Expected 15 recommendations from 3 models.")

merged = merged.drop(columns=["_merge"])

summary = []

# Пресметување на Precision@5
for model, group in merged.groupby("model"):
    total = len(group)

    if total != 5 or set(group["rank"]) != {1, 2, 3, 4, 5}:
        raise ValueError(f"Invalid recommendation ranks: {model}")

    relevant = int((group["relevant"] == 1).sum())
    not_relevant = int((group["relevant"] == 0).sum())
    unsure = int(group["relevant"].isna().sum())

    min_precision = relevant / total * 100
    max_precision = (relevant + unsure) / total * 100

    summary.append({
        "model": model,
        "total_recommendations": total,
        "relevant": relevant,
        "not_relevant": not_relevant,
        "unsure": unsure,
        "min_precision_at_5": round(min_precision, 2),
        "max_precision_at_5": round(max_precision, 2)
    })

summary_df = pd.DataFrame(summary)

# Зачувување на резултатите
merged.to_csv(
    RESULTS_DIR / "paraphrase_human_labeled_results.csv",
    index=False,
    encoding="utf-8-sig"
)

summary_df.to_csv(
    RESULTS_DIR / "paraphrase_human_precision_summary.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n--- PARAPHRASED QUERY EVALUATION ---\n")

print("Unique reviewed cases:", len(reviews))
print("Relevant:", (reviews["relevant"] == 1).sum())
print("Not relevant:", (reviews["relevant"] == 0).sum())
print("Unsure:", reviews["relevant"].isna().sum())

print("\n--- MODEL PERFORMANCE ---\n")
print(summary_df.to_string(index=False))

print("\nResults saved successfully!")