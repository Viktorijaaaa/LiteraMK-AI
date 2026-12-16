
import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="Human Relevance Evaluation",
    layout="wide"
)

REVIEW_PATH = Path("evaluation/results/paraphrase_relevance_review.csv")
BOOKS_PATH = Path("data/processed/books.csv")


# Vcituvanje na podatocite

@st.cache_data
def load_books():
    return pd.read_csv(BOOKS_PATH)


books = load_books()

review = pd.read_csv(
    REVIEW_PATH,
    dtype={"relevant": str, "reason": str},
    keep_default_na=False
)


# Naslov i napredok

st.title("Paraphrased Query Relevance Evaluation")

completed = review["relevant"].isin(["0", "1"]).sum()
total = len(review)

st.write(f"Completed reviews: {completed}/{total}")
st.progress(float(completed / total))


# Izbor na preporaka za ocenuvanje

pending = review[
    ~review["relevant"].isin(["0", "1"])
]

default_id = (
    int(pending.iloc[0]["review_id"])
    if not pending.empty
    else 1
)

review_id = st.number_input(
    "Review ID",
    min_value=1,
    max_value=total,
    value=default_id,
    step=1
)

row = review[
    review["review_id"] == review_id
].iloc[0]

st.divider()

st.subheader("Search query")
st.info(row["paraphrased_query"])
st.subheader(row["title"])

st.write(f"Author: {row['author']}")
st.write(f"Genre: {row['genre']}")


# Pronagjanje na sodrzinata na knigata

matched = books[
    (books["title"] == row["title"])
    & (books["author"] == row["author"])
]

if not matched.empty:

    text = str(matched.iloc[0]["text"])
    words = text.split()

    st.subheader("Book content")

    # Prikazuvanje delovi od razlicni pozicii

    positions = [
        ("Beginning", 0),
        ("25% of the book", int(len(words) * 0.25)),
        ("Middle", int(len(words) * 0.50)),
        ("75% of the book", int(len(words) * 0.75)),
        ("Ending", max(0, len(words) - 350))
    ]

    for label, start in positions:

        with st.expander(label):

            excerpt = " ".join(
                words[start:start + 350]
            )

            st.write(excerpt)

    # Dopolnitelno prebaruvanje niz knigata

    keyword = st.text_input(
        "Search inside the book",
        key=f"search_{review_id}"
    )

    if keyword.strip():

        position = text.lower().find(
            keyword.strip().lower()
        )

        if position >= 0:

            start = max(0, position - 600)
            end = min(len(text), position + 1000)

            st.write(text[start:end])

        else:

            st.info("Keyword not found.")

else:

    st.warning("Book content not found.")


# Nezavisna covečka procenka

st.divider()

st.subheader("Relevance assessment")

st.write(
    "Evaluate whether the book has a meaningful "
    "thematic connection to at least one requested theme."
)

options = [
    "Unsure",
    "Relevant",
    "Not relevant"
]

current_label = row["relevant"]

default_index = {
    "1": 1,
    "0": 2
}.get(current_label, 0)

assessment = st.radio(
    "Is this book relevant?",
    options,
    index=default_index,
    key=f"assessment_{review_id}"
)

reason = st.text_area(
    "Reason for your assessment",
    value=row["reason"],
    key=f"reason_{review_id}"
)


# Zacuvuvanje na procenkata

if st.button("Save assessment", type="primary"):

    labels = {
        "Relevant": "1",
        "Not relevant": "0",
        "Unsure": ""
    }

    if not reason.strip():

        st.warning("Please enter a short reason.")

    else:

        mask = review["review_id"] == review_id

        review.loc[mask, "relevant"] = labels[assessment]
        review.loc[mask, "reason"] = reason.strip()

        review.to_csv(
            REVIEW_PATH,
            index=False,
            encoding="utf-8-sig"
        )

        st.success("Assessment saved successfully!")

        st.rerun()
