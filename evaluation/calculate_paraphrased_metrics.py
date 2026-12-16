
import pandas as pd

# Gi vchituvame rezultatite od testiranjeto
df = pd.read_csv("evaluation/results/paraphrased_results.csv")

assert len(df) == 75

# Zemame eden rezultat za sekoe baranje i model
query_results = (
    df.groupby(["original_query", "model"])
    .agg(
        common_books=("common_books", "first"),
        response_time=("response_time", "first")
    )
    .reset_index()
)

# Presmetuvame procent na isti preporaki
query_results["overlap_at_5"] = (
    query_results["common_books"] / 5
)

# Presmetuvame finalni metriki za sekoj model
summary = query_results.groupby("model").agg(
    total_common_books=("common_books", "sum"),
    average_overlap_at_5=("overlap_at_5", "mean"),
    average_response_time=("response_time", "mean")
)

# Go pretvorame overlap vo procenti
summary["overlap_percentage"] = (
    summary["average_overlap_at_5"] * 100
)

# Gi zachuvuvame rezultatite
query_results.to_csv(
    "evaluation/results/paraphrased_query_metrics.csv",
    index=False,
    encoding="utf-8-sig"
)

summary.to_csv(
    "evaluation/results/paraphrased_summary.csv",
    encoding="utf-8-sig"
)

# Gi prikazuvame rezultatite
print("\n===== OVERLAP PER QUERY =====")
print(query_results.to_string(index=False))

print("\n===== PARAPHRASED QUERY SUMMARY =====")
print(summary.round(6).to_string())

print("\nResults saved successfully!")
