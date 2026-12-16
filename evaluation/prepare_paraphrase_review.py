
import pandas as pd
from pathlib import Path

# Vcituvanje na prethodnite rezultati
df = pd.read_csv("evaluation/results/paraphrased_results.csv")

# Izbor na edno parafrazirano baranje
selected = df[
    df["original_query"] == "слобода татковина"
].copy()

if selected.empty:
    raise ValueError("Selected query not found.")

# Otstranuvanje na povtoreni knigi
review = selected[
    [
        "original_query",
        "paraphrased_query",
        "title",
        "author",
        "genre"
    ]
].drop_duplicates()

# Mesanje na redosledot
review = review.sample(
    frac=1,
    random_state=42
).reset_index(drop=True)

# Dodavanje identifikator
review.insert(
    0,
    "review_id",
    range(1, len(review) + 1)
)

# Koloni za ocenuvanje
review["relevant"] = ""
review["reason"] = ""

# Zacuvuvanje na rezultatite
output_path = Path(
    "evaluation/results/paraphrase_relevance_review.csv"
)

if output_path.exists():
    raise FileExistsError("Review file already exists.")

review.to_csv(
    output_path,
    index=False,
    encoding="utf-8-sig"
)

print("\n--- PARAPHRASE REVIEW PREPARATION ---")

print("Original query: слобода татковина")

print(
    "Paraphrased query: "
    "независност и припадност кон родната земја"
)

print(f"Total recommendations: {len(selected)}")
print(f"Unique review cases: {len(review)}")
print(f"Duplicates avoided: {len(selected) - len(review)}")

print("\n--- BOOKS FOR REVIEW ---")

print(
    review[
        ["review_id", "title", "author"]
    ].to_string(index=False)
)

print("\nResults saved successfully!")
