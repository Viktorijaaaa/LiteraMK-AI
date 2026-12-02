import pandas as pd
import numpy as np
import time
from pathlib import Path
from sentence_transformers import SentenceTransformer

# Gi vchituvame site tekstualni delovi
df = pd.read_csv(
    "data/processed/book_chunks.csv",
    dtype={"code": str}
)

print("Total chunks:", len(df))

# Go vchituvame prethodno obucheniot model
model = SentenceTransformer(
    "intfloat/multilingual-e5-small",
    device="cpu"
)

# Gi podgotvuvame tekstovite za E5 modelot
texts = [
    "passage: " + text
    for text in df["chunk_text"]
]

# Proverka na brojot na tokeni
print("\nChecking token lengths...")

token_lengths = [
    len(model.tokenizer.encode(
        text,
        truncation=False
    ))
    for text in texts
]

exceeded = sum(
    n > model.max_seq_length
    for n in token_lengths
)

print("Maximum tokens:", max(token_lengths))
print("Chunks exceeding token limit:", exceeded)

# Ne dozvoluvame tivko skratuvanje na tekstot
if exceeded > 0:
    raise ValueError(
        "Some chunks exceed the model token limit."
    )

# Kreirame papka za semantichkite vektori
output_dir = Path("data/processed/embeddings")
output_dir.mkdir(parents=True, exist_ok=True)

# Golemina na grupa za zachuvuvanje
BLOCK_SIZE = 1000

# Zapochnuvame so merenje na vremeto
start = time.perf_counter()

# Gi obrabotuvame tekstovite vo grupi
for block_start in range(0, len(texts), BLOCK_SIZE):

    block_end = min(
        block_start + BLOCK_SIZE,
        len(texts)
    )

    block_number = block_start // BLOCK_SIZE

    output_file = output_dir / (
        f"embeddings_{block_number:03d}.npy"
    )

    # Ako grupata e vekje obrabotena, ja preskoknuvame
    if output_file.exists():
        print("Skipping existing block:", block_number)
        continue

    print(
        f"\nProcessing chunks "
        f"{block_start + 1}-{block_end} "
        f"of {len(texts)}"
    )

    # Kreirame semantichki vektori
    embeddings = model.encode(
        texts[block_start:block_end],
        batch_size=16,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    # Gi zachuvuvame vektorite
    np.save(output_file, embeddings)

    print("Saved:", output_file)

# Gi spojuvame site grupi vo edna matrica
all_embeddings = np.concatenate([
    np.load(
        output_dir / f"embeddings_{i:03d}.npy"
    )
    for i in range(
        (len(texts) + BLOCK_SIZE - 1) // BLOCK_SIZE
    )
], axis=0)

# Proverka na konechnata matrica
assert all_embeddings.shape == (len(df), 384)

# Gi zachuvuvame site embeddings
np.save(
    "data/processed/book_embeddings.npy",
    all_embeddings
)

elapsed = time.perf_counter() - start

print("\n===== EMBEDDING RESULTS =====")
print("Total books:", df["code"].nunique())
print("Total chunks:", len(df))
print("Embedding shape:", all_embeddings.shape)
print(f"Processing time: {elapsed / 60:.2f} minutes")

print("\nEmbeddings saved successfully!")