import pandas as pd
import re
from collections import Counter

# Vcituvanje na datasetot
df = pd.read_csv("data/processed/books.csv")

# Makedonski bukvi
MACEDONIAN_LETTERS = "абвгдѓежзѕијклљмнњопрстќуфхцчџш"

# Brojac na zborovi
word_counts = Counter()

# Izvlekuvanje na zborovi od site knigi
for text in df["text"].dropna():

    text = str(text).lower()

    words = re.findall(
        rf"[{MACEDONIAN_LETTERS}]+",
        text
    )

    word_counts.update(words)

# Kreiranje tabela so zborovi i nivnata frekvencija
vocabulary = pd.DataFrame(
    word_counts.most_common(),
    columns=["word", "frequency"]
)

# Zacuvuvanje na recnikot
vocabulary.to_csv(
    "data/processed/vocabulary.csv",
    index=False,
    encoding="utf-8-sig"
)

# Prikazuvanje na rezultatite
print("\n--- VOCABULARY RESULTS ---")

print(f"Total books: {len(df)}")
print(f"Total words: {sum(word_counts.values())}")
print(f"Unique words: {len(vocabulary)}")

print("\n--- TOP 20 MOST FREQUENT WORDS ---")
print(vocabulary.head(20).to_string(index=False))

print("\nVocabulary saved successfully!")