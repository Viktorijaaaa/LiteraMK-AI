import pandas as pd

# Gi vchituvame literaturnite dela
df = pd.read_csv(
    "data/processed/books.csv",
    dtype={"code": str}
)

# Golemina na eden tekstualen del
CHUNK_SIZE = 150

# Preklopuvanje megju tekstualnite delovi
OVERLAP = 30

chunks = []

# Pominuvame niz sekoe literaturno delo
for _, book in df.iterrows():

    words = str(book["text"]).split()

    chunk_id = 0

    # Go delime tekstot na pomali delovi
    for start in range(0, len(words), CHUNK_SIZE - OVERLAP):

        chunk_words = words[start:start + CHUNK_SIZE]

        chunk_text = " ".join(chunk_words)

        chunk_id += 1

        chunks.append({
            "code": book["code"],
            "title": book["title"],
            "author": book["author"],
            "genre": book["genre"],
            "chunk_id": chunk_id,
            "chunk_text": chunk_text
        })

        if start + CHUNK_SIZE >= len(words):
            break

# Kreirame DataFrame
chunks_df = pd.DataFrame(chunks)

# Gi zachuvuvame tekstualnite delovi
chunks_df.to_csv(
    "data/processed/book_chunks.csv",
    index=False,
    encoding="utf-8-sig"
)

# Prikazuvame informacii za rezultatite
print("\n===== TEXT CHUNKING RESULTS =====")

print("Total books:", len(df))
print("Total chunks:", len(chunks_df))
print("Chunk size:", CHUNK_SIZE)
print("Overlap:", OVERLAP)

print("\nFirst 5 chunks:")

print(
    chunks_df[
        ["title", "chunk_id"]
    ].head().to_string(index=False)
)

print("\nChunks saved successfully!")