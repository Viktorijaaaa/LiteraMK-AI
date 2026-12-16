
import pandas as pd
import time
from pathlib import Path

from src.recommenders.baseline import baseline_search
from src.recommenders.tfidf import recommend_books
from src.recommenders.semantic import recommend_semantic

from evaluation.warmup import warm_up_recommenders

warm_up_recommenders(include_semantic=True)

# Vcituvanje na prosirenite test baranja
queries = pd.read_csv(
    "evaluation/results/extended_evaluation_queries.csv"
)

# Definiranje na trite algoritmi
models = {
    "Ranked Keyword Baseline": baseline_search,
    "TF-IDF": recommend_books,
    "Semantic Embeddings": recommend_semantic
}

# Pateka za zacuvuvanje na rezultatite
output_path = Path(
    "evaluation/results/extended_evaluation_results.csv"
)

# Zastita od prebrisuvanje na prethodni rezultati
if output_path.exists():
    raise FileExistsError(
        "Results already exist. Save a backup before running again."
    )

results = []
timing_results = []

# Testiranje na sekoe baranje
for _, row in queries.iterrows():

    query_id = row["query_id"]
    query = row["query"]

    print(f"\nQuery {query_id}: {query}")

    # Testiranje na sekoj algoritam
    for model_name, recommend_function in models.items():

        # Merenje na vremeto
        start = time.perf_counter()

        recommendations = recommend_function(query)

        end = time.perf_counter()

        response_time = end - start

        # Zacuvuvanje na vremeto i brojot na preporaki
        timing_results.append({
            "query_id": query_id,
            "query": query,
            "model": model_name,
            "recommendation_count": len(recommendations),
            "response_time": response_time
        })

        # Zacuvuvanje na sekoja preporacana kniga
        for rank, (_, book) in enumerate(
            recommendations.iterrows(),
            start=1
        ):

            results.append({
                "query_id": query_id,
                "query": query,
                "model": model_name,
                "rank": rank,
                "title": book["title"],
                "author": book["author"],
                "genre": book["genre"],
                "response_time": response_time,
                "relevant": ""
            })

        print(
            f"{model_name}: "
            f"{len(recommendations)} books, "
            f"{response_time:.4f} seconds"
        )

# Kreiranje tabeli
df = pd.DataFrame(results)
timing_df = pd.DataFrame(timing_results)

# Zacuvuvanje na rezultatite
df.to_csv(
    output_path,
    index=False,
    encoding="utf-8-sig"
)

timing_df.to_csv(
    "evaluation/results/extended_evaluation_timings.csv",
    index=False,
    encoding="utf-8-sig"
)

# Presmetuvanje na prosecno vreme po algoritam
summary = timing_df.groupby("model").agg(
    total_queries=("query_id", "count"),
    total_recommendations=("recommendation_count", "sum"),
    average_response_time=("response_time", "mean")
).reset_index()

summary.to_csv(
    "evaluation/results/extended_timing_summary.csv",
    index=False,
    encoding="utf-8-sig"
)

# Prikazuvanje na konecnite rezultati
print("\n--- EXTENDED EVALUATION SUMMARY ---")

print(f"Total queries: {len(queries)}")
print(f"Total models: {len(models)}")
print(f"Total recommendations: {len(df)}")

print("\n--- MODEL COMPARISON ---")
print(summary.to_string(index=False))

print("\nResults saved successfully!")
print("Relevance labels are pending human evaluation.")
