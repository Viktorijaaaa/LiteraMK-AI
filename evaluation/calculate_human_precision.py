import pandas as pd

# Vcituvanje na preporakite i covekovite procenki
results = pd.read_csv("evaluation/results/extended_evaluation_results.csv")
reviews = pd.read_csv("evaluation/results/human_relevance_review.csv")

# Izbor na baranjeto za evaluacija
query_id = 6

results = results[results["query_id"] == query_id].copy()
reviews = reviews[reviews["query_id"] == query_id].copy()

# Gi otstranuvame prethodnite prazni ocenki
results = results.drop(columns=["relevant"], errors="ignore")

# Povrzuvanje na preporakite so procenkite
merged = results.merge(
    reviews[
        ["query_id", "title", "author", "relevant", "reason"]
    ],
    on=["query_id", "title", "author"],
    how="left",
    validate="many_to_one",
    indicator=True
)

# Proverka dali site preporaki se povrzani
if len(merged) != 15 or (merged["_merge"] != "both").any():
    raise ValueError("Recommendation matching failed.")

summary = []

# Presmetuvanje na rezultatite za sekoj model
for model, group in merged.groupby("model"):

    total = len(group)

    if total != 5:
        raise ValueError(f"Expected 5 recommendations for {model}")

    relevant = (group["relevant"] == 1).sum()
    not_relevant = (group["relevant"] == 0).sum()
    unsure = group["relevant"].isna().sum()

    # Dolna i gorna granica na Precision@5
    min_precision = relevant / 5
    max_precision = (relevant + unsure) / 5

    summary.append({
        "model": model,
        "total_recommendations": total,
        "relevant": relevant,
        "not_relevant": not_relevant,
        "unsure": unsure,
        "min_precision_at_5": round(min_precision * 100, 2),
        "max_precision_at_5": round(max_precision * 100, 2)
    })

summary_df = pd.DataFrame(summary)

# Prikazuvanje na rezultatite
print("\n--- HUMAN RELEVANCE EVALUATION ---")
print("Query: осаменост и тага")

print("\n--- RECOMMENDATIONS AND LABELS ---")
print(
    merged[
        ["model", "rank", "title", "relevant"]
    ].to_string(index=False)
)

print("\n--- PRECISION@5 RESULTS (%) ---")
print(summary_df.to_string(index=False))

# Zacuvuvanje na rezultatite
merged.drop(columns=["_merge"]).to_csv(
    "evaluation/results/human_evaluation_labeled_results.csv",
    index=False,
    encoding="utf-8-sig"
)

summary_df.to_csv(
    "evaluation/results/human_precision_summary.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nResults saved successfully!")