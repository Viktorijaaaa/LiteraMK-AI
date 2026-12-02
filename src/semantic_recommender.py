
import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer

# Gi vchituvame tekstualnite delovi od knigite
df = pd.read_csv(
    "data/processed/book_chunks.csv",
    dtype={"code": str}
)

# Gi vchituvame prethodno generiranite embeddings
book_embeddings = np.load(
    "data/processed/book_embeddings.npy"
)

# Proveruvame dali se sovpagja brojot na chunks
assert book_embeddings.shape == (len(df), 384)

# Go vchituvame prethodno obucheniot AI model
model = SentenceTransformer(
    "intfloat/multilingual-e5-small",
    device="cpu"
)


def recommend_semantic(query):

    # Go chistime vnesot od korisnikot
    query = query.strip().lower()

    # Proveruvame dali vnesot e prazen
    if not query:
        return pd.DataFrame()

    # Go pretvorame korisnichkiot vnes vo embedding
    query_embedding = model.encode(
        ["query: " + query],
        normalize_embeddings=True
    )

    # Presmetuvame cosine similarity
    scores = (
        book_embeddings @ query_embedding[0]
    )

    # Kreirame kopija od podatocite
    results = df.copy()

    # Dodavame rezultat za semantichka slichnost
    results["similarity_score"] = scores

    # Gi sortirame chunks spored slichnosta
    results = results.sort_values(
        by="similarity_score",
        ascending=False
    )

    # Gi zemame trite najrelevantni chunks od sekoja kniga
    top_chunks = results.groupby(
        "code",
        sort=False
    ).head(3)

    # Presmetuvame prosechen rezultat za sekoja kniga
    book_results = top_chunks.groupby(
        ["code", "title", "author", "genre"],
        as_index=False
    )["similarity_score"].mean()

    # Gi sortirame knigite spored rezultatot
    book_results = book_results.sort_values(
        by="similarity_score",
        ascending=False
    )

    # Gi vrakjame pette najrelevantni knigi
    return book_results[
        ["title", "author", "genre", "similarity_score"]
    ].head(5)


# Testiranje preku terminal
if __name__ == "__main__":

    print("\n===== SEMANTIC RECOMMENDER =====")
    print("Books loaded:", df["code"].nunique())
    print("Chunks loaded:", len(df))
    print("Embedding shape:", book_embeddings.shape)

    query = input("\nEnter your interests: ")

    recommendations = recommend_semantic(query)

    if recommendations.empty:
        print("No recommendations found.")

    else:
        print("\n===== TOP 5 SEMANTIC RECOMMENDATIONS =====")
        print(recommendations.to_string(index=False))
