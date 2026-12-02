import pandas as pd

# Gi vchituvame literaturnite dela
df = pd.read_csv("data/processed/books.csv", dtype={"code": str})


def baseline_search(query):

    # Go chistime vneseniot tekst
    query = query.strip().lower()

    # Proveruvame dali vnesot e prazen
    if not query:
        return pd.DataFrame()

    # Go delime vnesot na posebni zborovi
    keywords = list(dict.fromkeys(query.split()))

    # Pravime kopija od datasetot
    results = df.copy()

    # Na pochetok sekoja kniga ima score 0
    results["baseline_score"] = 0

    # Proveruvame dali sekoj zbor se naogja vo tekstot
    for keyword in keywords:

        matches = results["text"].str.contains(
            keyword,
            case=False,
            regex=False,
            na=False
        )

        # Dodavame 1 poen za sekoj pronajden zbor
        results["baseline_score"] += matches.astype(int)

    # Gi otstranuvame knigite bez sovpagjanja
    results = results[results["baseline_score"] > 0]

    # Gi sortirame spored brojot na pronajdeni zborovi
    results = results.sort_values(
        by="baseline_score",
        ascending=False,
        kind="stable"
    )

    # Gi vrakjame prvite 5 rezultati
    return results[
        ["title", "author", "genre", "baseline_score"]
    ].head(5)


if __name__ == "__main__":

    print("Books loaded:", len(df))

    query = input("Enter your interests: ")

    results = baseline_search(query)

    if results.empty:
        print("No matching books found.")

    else:
        print("\nTOP 5 BASELINE RESULTS")
        print(results.to_string(index=False))