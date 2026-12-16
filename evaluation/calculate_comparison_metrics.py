import pandas as pd

# Gi vchituvame rezultatite od dvata modeli
df = pd.read_csv("evaluation/results/model_comparison.csv")

# Ocenki za relevantnost za sekoe prebaruvanje
# 1 = relevantna preporaka
# 0 = nerelevantna preporaka

relevance_labels = {
    "љубов семејство традиција": {
        "Baseline": [1, 1, 1, 1, 1],
        "TF-IDF": [1, 1, 1, 1, 1]
    },
    "војна историја Македонија": {
        "Baseline": [1, 1, 1, 1, 1],
        "TF-IDF": [1, 1, 1, 1, 1]
    },
    "природа живот среќа": {
        "Baseline": [0, 1, 1, 1, 1],
        "TF-IDF": [1, 1, 1, 1, 0]
    },
    "пријателство детство": {
        "Baseline": [1, 1, 1, 1, 1],
        "TF-IDF": [1, 1, 1, 1, 1]
    },
    "слобода татковина": {
        "Baseline": [1, 1, 1, 1, 1],
        "TF-IDF": [1, 1, 1, 1, 1]
    }
}

# Gi vnesuvame ocenkite vo DataFrame
for query, models in relevance_labels.items():
    for model, labels in models.items():
        for rank, label in enumerate(labels, start=1):

            df.loc[
                (df["query"] == query) &
                (df["model"] == model) &
                (df["rank"] == rank),
                "relevant"
            ] = label

# Proverka dali site preporaki se oceneti
if len(df) != 50 or df["relevant"].isna().any():
    raise ValueError("Evaluation results are incomplete.")

df["relevant"] = df["relevant"].astype(int)

# Gi zachuvuvame ocenetite rezultati
df.to_csv(
    "evaluation/results/model_comparison.csv",
    index=False,
    encoding="utf-8-sig"
)

# Presmetuvanje Precision@5 za sekoe prebaruvanje
precision = df.groupby(
    ["query", "model"]
)["relevant"].sum() / 5

print("\n===== PRECISION@5 PER QUERY =====")
print(precision.to_string())

# Presmetuvanje prosechen Precision@5
average_precision = precision.groupby("model").mean()

# Go zemame vremeto samo ednash za sekoe prebaruvanje
response_times = df.groupby(
    ["query", "model"]
)["response_time"].first()

average_time = response_times.groupby("model").mean()

# Kreiranje tabela so konechni rezultati
summary = pd.DataFrame({
    "total_recommendations": df.groupby("model").size(),
    "relevant_recommendations": df.groupby("model")["relevant"].sum(),
    "average_precision_at_5": average_precision,
    "average_response_time": average_time
})

# Prikazuvanje na konechnite rezultati
print("\n===== FINAL MODEL COMPARISON =====")
print(summary.to_string())

# Zachuvuvanje na konechnite rezultati
summary.to_csv(
    "evaluation/results/comparison_summary.csv",
    encoding="utf-8-sig"
)

print("\nResults saved successfully!")
print("File: evaluation/results/comparison_summary.csv")