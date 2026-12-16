from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Go vchituvame prethodno obucheniot model
model = SentenceTransformer("intfloat/multilingual-e5-small")

# Interes na korisnikot
query = "љубов и семејство"

# Primeri na tekstovi so razlichni temi
texts = [
    "Романтична приказна за двајца вљубени.",
    "Приказна за родители, деца и семејни односи.",
    "Историја на војните во Македонија.",
    "Компјутери, технологија и програмирање."
]

# Go pretvorame query vo semantichki vektor
query_embedding = model.encode(
    ["query: " + query],
    normalize_embeddings=True
)

# Gi pretvorame tekstovite vo semantichki vektori
text_embeddings = model.encode(
    ["passage: " + text for text in texts],
    normalize_embeddings=True
)

# Presmetuvame cosine similarity
scores = cosine_similarity(
    query_embedding,
    text_embeddings
)[0]

# Gi prikazuvame rezultatite
print("\n===== SEMANTIC SIMILARITY TEST =====")
print("Query:", query)
print("Embedding shape:", query_embedding.shape)

for text, score in sorted(
    zip(texts, scores),
    key=lambda item: item[1],
    reverse=True
):
    print(f"\nText: {text}")
    print(f"Similarity: {score:.4f}")