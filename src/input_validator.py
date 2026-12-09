import re
import pandas as pd
from pathlib import Path

# Makedonska azbuka
MACEDONIAN_LETTERS = "абвгдѓежзѕијклљмнњопрстќуфхцчџш"

# Pateka do generiraniot recnik
VOCABULARY_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "processed"
    / "vocabulary.csv"
)

# Vcituvanje na recnikot
vocabulary_df = pd.read_csv(VOCABULARY_PATH)

# Kreiranje set za brzo prebaruvanje
VOCABULARY = set(
    vocabulary_df["word"].dropna().astype(str)
)

# Minimalen procent na poznati zborovi
MIN_KNOWN_RATIO = 0.60


def validate_query(query):

    # Normalizacija na vnesot
    query = query.strip().lower()

    # Proverka za prazen vnes
    if not query:
        return False, "Ве молиме внесете ги вашите интереси."

    # Proverka za dozvoleni znaci
    if not re.fullmatch(
        rf"[{MACEDONIAN_LETTERS}\s,.\-!?]+",
        query
    ):
        return False, "Ве молиме внесете текст на македонски јазик."

    # Izvlekuvanje na zborovite
    words = re.findall(
        rf"[{MACEDONIAN_LETTERS}]+",
        query
    )

    if not words:
        return False, "Внесете најмалку еден збор."

    # Proverka za prekumerno povtoruvanje
    for word in words:
        if re.search(r"(.)\1{3,}", word):
            return False, "Внесениот текст содржи невалидни зборови."

    # Broenje na poznati zborovi
    known_words = [
        word for word in words
        if word in VOCABULARY
    ]

    # Presmetuvanje na odnosot
    known_ratio = len(known_words) / len(words)

    # Proverka na minimalniot odnos
    if known_ratio < MIN_KNOWN_RATIO:
        return False, (
            "Внесот содржи премногу непрепознаени зборови. "
            "Обидете се со поинаква формулација."
        )

    return True, ""