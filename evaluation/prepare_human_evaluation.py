
import pandas as pd
from pathlib import Path

# Vcituvanje na rezultatite
df = pd.read_csv(
    "evaluation/results/extended_evaluation_results.csv"
)

# Izbor na unikatni kombinacii na baranje i kniga
review = df[
    ["query_id", "query", "title", "author", "genre"]
].drop_duplicates()

# Mesanje na redosledot za sekoe baranje
review = review.sample(
    frac=1,
    random_state=42
).sort_values(
    "query_id",
    kind="stable"
).reset_index(drop=True)

# Dodavanje identifikator
review.insert(
    0,
    "review_id",
    range(1, len(review) + 1)
)

# Koloni za nezavisna covečka procenka
review["relevant"] = ""
review["reason"] = ""

# Pateka za zacuvuvanje
output_path = Path(
    "evaluation/results/human_relevance_review.csv"
)

# Zastita od prebrisuvanje na ocenki
if output_path.exists():
    raise FileExistsError(
        "Human evaluation file already exists."
    )

# Zacuvuvanje na tabelata
review.to_csv(
    output_path,
    index=False,
    encoding="utf-8-sig"
)

print("\n--- HUMAN EVALUATION PREPARATION ---")

print(f"Original recommendations: {len(df)}")
print(f"Unique review cases: {len(review)}")
print(f"Duplicate reviews avoided: {len(df) - len(review)}")

print("\n--- REVIEW CASES PER QUERY ---")

print(
    review.groupby(
        ["query_id", "query"]
    ).size().to_string()
)

print("\nHuman evaluation file saved successfully!")
