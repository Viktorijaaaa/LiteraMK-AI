import pandas as pd

# Vcituvanje na prethodno dobienite rezultati
df = pd.read_csv("evaluation/results/similarity_threshold_results.csv")

# Razlicni granici za testiranje
thresholds = [
    0.83, 0.84, 0.85, 0.855,
    0.86, 0.865, 0.87, 0.88
]

results = []

for threshold in thresholds:

    # Predviduvanje spored similarity threshold
    accepted = df["top_score"] >= threshold

    valid = df["query_type"] == "valid"
    invalid = df["query_type"] == "invalid"

    # Pravilno prifateni validni baranja
    tp = (accepted & valid).sum()

    # Pravilno odbieni nevalidni baranja
    tn = (~accepted & invalid).sum()

    # Pogresno prifateni nevalidni baranja
    fp = (accepted & invalid).sum()

    # Pogresno odbieni validni baranja
    fn = (~accepted & valid).sum()

    accuracy = (tp + tn) / len(df)

    results.append({
        "threshold": threshold,
        "true_positive": tp,
        "true_negative": tn,
        "false_positive": fp,
        "false_negative": fn,
        "accuracy": round(accuracy * 100, 2)
    })

# Kreiranje tabela so rezultati
summary = pd.DataFrame(results)

summary.to_csv(
    "evaluation/results/threshold_evaluation.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n--- THRESHOLD EVALUATION ---")
print(summary.to_string(index=False))

print("\nResults saved successfully!")