from collections import Counter
from importlib.metadata import version

import pandas as pd
import py3langid as langid

from src.config import PROJECT_ROOT
from src.data_access import load_books


LANGUAGE_NAMES = {
    "mk": "Macedonian",
    "sq": "Albanian",
    "tr": "Turkish",
    "sr": "Serbian",
    "bg": "Bulgarian",
    "en": "English",
    "und": "Uncertain"
}

RESULTS_DIR = PROJECT_ROOT / "evaluation" / "results"


def identify_book_language(text):

    words = str(text).split()

    predictions = []

    # Analiza na tri razlichni delovi od knigata

    for position in [0.20, 0.50, 0.80]:

        start = max(
            0,
            int(len(words) * position) - 150
        )

        sample = " ".join(
            words[start:start + 300]
        )

        if sample:

            language, _ = langid.classify(sample)

            predictions.append(language)

        else:

            predictions.append("und")

    # Izbor na najchesto prepoznat jazik

    language, agreement = Counter(
        predictions
    ).most_common(1)[0]

    if agreement < 2:
        language = "und"

    return language, agreement, predictions


def main():

    books = load_books()

    results = []

    for row in books.itertuples():

        language, agreement, predictions = (
            identify_book_language(row.text)
        )

        results.append({
            "code": row.code,
            "title": row.title,
            "author": row.author,
            "sample_1": predictions[0],
            "sample_2": predictions[1],
            "sample_3": predictions[2],
            "predicted_language": language,
            "language_name": LANGUAGE_NAMES.get(
                language, language
            ),
            "agreement": agreement,
            "requires_review": agreement < 3
        })

    results_df = pd.DataFrame(results)

    summary = (
        results_df["language_name"]
        .value_counts()
        .rename_axis("language")
        .reset_index(name="book_count")
    )

    RESULTS_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    results_df.to_csv(
        RESULTS_DIR / "language_identification.csv",
        index=False,
        encoding="utf-8-sig"
    )

    summary.to_csv(
        RESULTS_DIR / "language_identification_summary.csv",
        index=False
    )

    print("\n--- LANGUAGE IDENTIFICATION ---")
    print("Model version:", version("py3langid"))
    print("Total books:", len(results_df))

    print("\n--- LANGUAGE DISTRIBUTION ---")
    print(summary.to_string(index=False))

    uncertain = results_df[
        results_df["requires_review"]
    ]

    print("\n--- CASES REQUIRING MANUAL REVIEW ---")
    print("Total:", len(uncertain))

    print(uncertain[
        [
            "title",
            "sample_1",
            "sample_2",
            "sample_3"
        ]
    ].to_string(index=False))

    print("\nResults saved successfully!")


if __name__ == "__main__":

    main()