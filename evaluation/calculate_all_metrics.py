
import pandas as pd

# Gi vchituvame rezultatite od site tri modeli
df = pd.read_csv("evaluation/results/all_models_comparison.csv")

# Proverka na brojot na preporaki
assert len(df) == 75

# Preliminarni ocenki za relevantnost
# 1 = relevantna preporaka
# 0 = nerelevantna preporaka

labels = {
    "љубов семејство традиција": {
        "Baseline": [1, 1, 1, 1, 1],
        "TF-IDF": [1, 1, 1, 1, 1],
        "Semantic": [1, 1, 1, 1, 1]
    },

    "војна историја Македонија": {
        "Baseline": [1, 1, 1, 1, 1],
        "TF-IDF": [1, 1, 1, 1, 1],
        "Semantic": [1, 1, 1, 1, 1]
    },

    "природа живот среќа": {
        "Baseline": [0, 1, 1, 1, 1],
        "TF-IDF": [1, 1, 1, 1, 0],
        "Semantic": [1, 1, 1, 1, 1]
    },

    "пријателство детство": {
        "Baseline": [1, 1, 1, 1, 1],
        "TF-IDF": [1, 1, 1, 1, 1],
        "Semantic": [1, 1, 1, 1, 1]
    },

    "слобода татковина": {
        "Baseline": [1, 1, 1, 1, 1],
        "TF-IDF": [1, 1, 1, 1, 1],
        "Semantic": [1, 1, 1, 0, 1]
    }
}

# Gi dodeluvame ocenkite spored query, model i rank
df["relevant"] = df.apply(
    lambda row: labels[row["query"]]
    [row["model"]][int(row["rank"]) - 1],
    axis=1
)

# Proveruvame dali sekoja preporaka ima ocenka
assert df["relevant"].notna().all()

# Gi zachuvuvame ocenетite rezultati
df.to_csv(
    "evaluation/results/all_models_comparison.csv",
    index=False,
    encoding="utf-8-sig"
)

# Presmetuvame Precision@5 za sekoe baranje
precision = (
    df.groupby(["query", "model"])["relevant"]
    .sum()
    .div(5)
    .reset_index(name="precision_at_5")
)

# Presmetuvame prosechen Precision@5 za sekoj model
average_precision = (
    precision.groupby("model")["precision_at_5"]
    .mean()
)

# Go zemame vremeto samo ednash za sekoe baranje
response_times = (
    df.groupby(["query", "model"])["response_time"]
    .first()
)

# Presmetuvame prosechno vreme za sekoj model
average_time = (
    response_times.groupby("model").mean()
)

# Kreirame finalna tabela
summary = pd.DataFrame({
    "total_recommendations":
        df.groupby("model").size(),

    "relevant_recommendations":
        df.groupby("model")["relevant"].sum(),

    "average_precision_at_5":
        average_precision,

    "average_response_time":
        average_time
})

# Gi zachuvuvame finalnite metriki
summary.to_csv(
    "evaluation/results/all_models_summary.csv",
    encoding="utf-8-sig"
)

precision.to_csv(
    "evaluation/results/all_models_precision.csv",
    index=False,
    encoding="utf-8-sig"
)

# Gi prikazuvame rezultatite
print("\n===== PRECISION@5 PER QUERY =====")
print(precision.to_string(index=False))

print("\n===== FINAL MODEL COMPARISON =====")
print(summary.round(6).to_string())

print("\nTotal evaluated recommendations:", len(df))

print("\nResults saved successfully!")
