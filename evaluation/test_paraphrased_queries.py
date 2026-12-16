
import pandas as pd
import time

from src.recommenders.baseline import baseline_search
from src.recommenders.tfidf import recommend_books
from src.recommenders.semantic import recommend_semantic

from evaluation.warmup import warm_up_recommenders

warm_up_recommenders(include_semantic=True)

# Originalni i parafrazirani baranja
queries = [
    (
        "љубов семејство традиција",
        "чувства меѓу блиските и наследени обичаи"
    ),
    (
        "војна историја Македонија",
        "вооружени конфликти и минатото на нашата земја"
    ),
    (
        "природа живот среќа",
        "убавината на околината и радоста на постоењето"
    ),
    (
        "пријателство детство",
        "другарување и спомени од најраните години"
    ),
    (
        "слобода татковина",
        "независност и припадност кон родната земја"
    )
]

# Trite metodi za preporaki
models = {
    "Baseline": baseline_search,
    "TF-IDF": recommend_books,
    "Semantic": recommend_semantic
}

all_results = []

# Testiranje na originalnite i parafraziranite baranja
for original, paraphrased in queries:

    print("\n" + "=" * 70)
    print("Original query:", original)
    print("Paraphrased query:", paraphrased)

    for model_name, recommend_function in models.items():

        # Preporaki za originalnoto baranje
        original_results = recommend_function(original)

        # Preporaki za parafraziranoto baranje
        start = time.perf_counter()

        new_results = recommend_function(paraphrased)

        elapsed = time.perf_counter() - start

        # Gi izdvojuvame naslovite i avtorite
        original_books = set(
            zip(
                original_results["title"],
                original_results["author"]
            )
        ) if not original_results.empty else set()

        new_books = set(
            zip(
                new_results["title"],
                new_results["author"]
            )
        ) if not new_results.empty else set()

        # Broj na isti preporaki
        overlap = len(original_books & new_books)

        print("\nMODEL:", model_name)
        print("Recommendations:", len(new_results))
        print("Common books:", overlap)
        print("Response time:", round(elapsed, 4))
        print(new_results.to_string(index=False))

        # Gi zachuvuvame rezultatite
        for rank, (_, book) in enumerate(
            new_results.iterrows(), start=1
        ):
            all_results.append({
                "original_query": original,
                "paraphrased_query": paraphrased,
                "model": model_name,
                "rank": rank,
                "title": book["title"],
                "author": book["author"],
                "genre": book["genre"],
                "common_books": overlap,
                "response_time": elapsed,
                "relevant": ""
            })

# Kreiranje CSV fajl
results_df = pd.DataFrame(all_results)

results_df.to_csv(
    "evaluation/results/paraphrased_results.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n===== PARAPHRASED QUERY TEST COMPLETED =====")
print("Total query pairs:", len(queries))
print("Total models:", len(models))
print("Total recommendations:", len(results_df))
print("Results saved successfully!")
