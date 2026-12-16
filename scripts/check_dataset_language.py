
import pandas as pd
import re

books = pd.read_csv("data/processed/books.csv")

results = []

# Proverka na pismoto vo sodrzinata
for _, book in books.iterrows():

    text = str(book["text"])

    cyrillic = len(re.findall(r"[\u0400-\u04FF]", text))
    latin = len(re.findall(r"[a-zA-ZÀ-ž]", text))

    total = cyrillic + latin

    cyrillic_ratio = cyrillic / total if total else 0
    latin_ratio = latin / total if total else 0

    if cyrillic_ratio >= 0.90:
        category = "Mostly Cyrillic"
    elif latin_ratio >= 0.90:
        category = "Mostly Latin"
    else:
        category = "Mixed or uncertain"

    results.append({
        "title": book["title"],
        "author": book["author"],
        "cyrillic_percentage": round(cyrillic_ratio * 100, 2),
        "latin_percentage": round(latin_ratio * 100, 2),
        "script_category": category
    })

df = pd.DataFrame(results)

print("\n--- DATASET SCRIPT ANALYSIS ---")
print(f"Total books: {len(df)}")

print("\n--- SCRIPT DISTRIBUTION ---")
print(df["script_category"].value_counts())

print("\n--- BOOKS REQUIRING ADDITIONAL REVIEW ---")

print(
    df[df["script_category"] != "Mostly Cyrillic"]
    .to_string(index=False)
)

df.to_csv(
    "evaluation/results/dataset_language_check.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nResults saved successfully!")
