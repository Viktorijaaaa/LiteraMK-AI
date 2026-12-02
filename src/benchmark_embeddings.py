import pandas as pd
import time
from sentence_transformers import SentenceTransformer

# Gi vchituvame tekstualnite delovi
df = pd.read_csv("data/processed/book_chunks.csv")

print("Total chunks:", len(df))

# Izbirame 100 sluchajni delovi za testiranje
sample = df.sample(
    n=min(100, len(df)),
    random_state=42
)

# Go vchituvame semantichkiot model
model = SentenceTransformer(
    "intfloat/multilingual-e5-small",
    device="cpu"
)

# Gi podgotvuvame tekstovite
texts = [
    "passage: " + text
    for text in sample["chunk_text"]
]

# Proveruvame kolku tokeni sodrzhi sekoj tekst
token_lengths = [
    len(model.tokenizer.encode(
        text,
        truncation=False
    ))
    for text in texts
]

print("Model token limit:", model.max_seq_length)
print("Maximum tokens:", max(token_lengths))

print(
    "Chunks exceeding token limit:",
    sum(n > model.max_seq_length for n in token_lengths)
)

# Zapochnuvame so merenje na vremeto
start = time.perf_counter()

# Kreirame semantichki vektori
embeddings = model.encode(
    texts,
    batch_size=16,
    normalize_embeddings=True,
    show_progress_bar=True
)

# Go presmetuvame vremeto
elapsed = time.perf_counter() - start

# Procenka za obrabotka na celiot dataset
estimated_time = elapsed / len(sample) * len(df)

print("\n===== EMBEDDING BENCHMARK =====")

print("Total chunks:", len(df))
print("Tested chunks:", len(sample))
print("Embedding shape:", embeddings.shape)
print(f"Processing time: {elapsed:.2f} seconds")
print(f"Estimated total time: {estimated_time / 60:.2f} minutes")
print(f"Estimated total time: {estimated_time / 3600:.2f} hours")