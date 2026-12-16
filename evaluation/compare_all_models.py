
import pandas as pd
import time
from pathlib import Path

from src.recommenders.baseline import baseline_search
from src.recommenders.tfidf import recommend_books
from src.recommenders.semantic import recommend_semantic

from evaluation.warmup import warm_up_recommenders

warm_up_recommenders(include_semantic=True)

# Gi vchituvame testirachkite baranja
queries = pd.read_csv("evaluation/results/evaluation_queries.csv")

# Gi definirame trite metodi za preporaki
models = {
    "Baseline": baseline_search,
    "TF-IDF": recommend_books,
    "Semantic": recommend_semantic
}

# Lista za zachuvuvanje na rezultatite
all_results = []

output_file = Path("evaluation/results/all_models_comparison.csv")

# Proveruvame dali vekje postojat rezultati
if output_file.exists():
    raise FileExistsError(
        "Comparison file already exists. "
        "Save or rename it before running again."
    )

# Go testirame sekoe korisnichko baranje
for _, row in queries.iterrows():

    query = row["query"]

    print("\n" + "=" * 60)
    print("QUERY:", query)
    print("=" * 60)

    # Go testirame sekoj model
    for model_name, recommend_function in models.items():

        print("\nMODEL:", model_name)

        # Go merime vremeto na izvrshuvanje
        start = time.perf_counter()

        recommendations = recommend_function(query)

        end = time.perf_counter()

        response_time = end - start

        print(f"Response time: {response_time:.4f} seconds")
        print("Recommendations:", len(recommendations))
        print(recommendations.to_string(index=False))

        # Gi zachuvuvame preporakite
        for rank, (_, book) in enumerate(
            recommendations.iterrows(),
            start=1
        ):

            all_results.append({
                "query": query,
                "model": model_name,
                "rank": rank,
                "title": book["title"],
                "author": book["author"],
                "genre": book["genre"],
                "response_time": response_time,
                "relevant": ""
            })

# Kreirame DataFrame so site rezultati
results_df = pd.DataFrame(all_results)

# Gi zachuvuvame rezultatite vo nov CSV fajl
results_df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

print("\n===== COMPARISON COMPLETED =====")
print("Total queries:", len(queries))
print("Total models:", len(models))
print("Total recommendations:", len(results_df))
print("Results saved to:", output_file)
