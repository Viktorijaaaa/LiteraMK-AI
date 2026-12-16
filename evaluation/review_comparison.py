import pandas as pd
import re

# Gi vchituvame knigite i rezultatite od sporedbata
books_df = pd.read_csv("data/processed/books.csv")
results_df = pd.read_csv("evaluation/results/model_comparison.csv")

# Prebaruvanje koe momentalno go proveruvame
query = "слобода татковина"

# Go delime prebaruvanjeto na zborovi
keywords = query.split()

# Gi zemame rezultatite za izbranoto prebaruvanje
recommendations = results_df[
    results_df["query"] == query
]

# Gi proveruvame unikatnite knigi
recommendations = recommendations.drop_duplicates(
    subset=["title", "author"]
)

for _, recommendation in recommendations.iterrows():

    title = recommendation["title"]
    author = recommendation["author"]

    # Ja pronagjame knigata vo datasetot
    book = books_df[
        (books_df["title"] == title) &
        (books_df["author"] == author)
    ]

    if book.empty:
        continue

    text = book.iloc[0]["text"]

    print("\n" + "=" * 70)
    print("Title:", title)
    print("Author:", author)

    for keyword in keywords:

        # Gi pronagjame sovpagjanjata na zborot
        matches = list(re.finditer(
            re.escape(keyword),
            text,
            re.IGNORECASE
        ))

        print("\nKeyword:", keyword)
        print("Number of matches:", len(matches))

        # Prikazuvame do 3 primeri so kontekst
        for match in matches[:3]:

            start = max(0, match.start() - 200)
            end = min(len(text), match.end() + 200)

            context = text[start:end]

            print("Context:", context)