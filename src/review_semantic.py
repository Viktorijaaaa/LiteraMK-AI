
import pandas as pd

from semantic_recommender import df, model, book_embeddings

# Gi vchituvame rezultatite od sporedbata
comparison = pd.read_csv(
    "tests/all_models_comparison.csv"
)

# Go definirame baranjeto shto go proveruvame
query = "слобода татковина"

# Gi izdvojuvame semantichkite preporaki
recommendations = comparison[
    (comparison["query"] == query)
    & (comparison["model"] == "Semantic")
]

# Go pretvorame baranjeto vo embedding
query_embedding = model.encode(
    ["query: " + query],
    normalize_embeddings=True
)

# Presmetuvame cosine similarity
scores = book_embeddings @ query_embedding[0]

# Gi dodavame rezultatite za sekoj chunk
results = df.copy()
results["similarity_score"] = scores

print("\n===== SEMANTIC RELEVANCE REVIEW =====")
print("Query:", query)

# Ja proveruvame sekoja preporachana kniga
for _, book in recommendations.iterrows():

    print("\n" + "=" * 70)

    print("Rank:", book["rank"])
    print("Title:", book["title"])
    print("Author:", book["author"])

    # Gi pronajduvame chunks od konkretnata kniga
    book_chunks = results[
        (results["title"] == book["title"])
        & (results["author"] == book["author"])
    ]

    # Gi zemame trite najrelevantni chunks
    top_chunks = book_chunks.nlargest(
        3, "similarity_score"
    )

    # Ja prikazuvame sodrzhinata za proverka
    for _, chunk in top_chunks.iterrows():

        print("\nChunk ID:", chunk["chunk_id"])

        print(
            "Similarity:",
            round(chunk["similarity_score"], 4)
        )

        print("\nText:")
        print(chunk["chunk_text"])
        print("-" * 70)
