import re

from src.config import MIN_KNOWN_RATIO
from src.data_access import load_vocabulary


# MAKEDONSKA AZBUKA

MACEDONIAN_LETTERS = "абвгдѓежзѕијклљмнњопрстќуфхцчџш"


# VALIDACIJA NA KORISNICHKIOT VNES

def validate_query(query):

    query = query.strip().lower()

    # Proverka za prazen vnes
    if not query:
        return False, "Ве молиме внесете ги вашите интереси."

    # Proverka za dozvoleni znaci
    if not re.fullmatch(
        rf"[{MACEDONIAN_LETTERS}\s,.\-!?]+",
        query
    ):
        return False, (
            "Ве молиме внесете текст на македонски јазик."
        )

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

            return False, (
                "Внесениот текст содржи невалидни зборови."
            )

    # Vchituvanje na recnikot
    vocabulary = load_vocabulary()

    # Broenje na poznati zborovi
    known_words = [
        word for word in words
        if word in vocabulary
    ]

    known_ratio = len(known_words) / len(words)

    # Proverka na minimalniot odnos
    if known_ratio < MIN_KNOWN_RATIO:

        return False, (
            "Внесот содржи премногу непознати зборови. "
            "Обидете се со поинаква формулација."
        )

    return True, ""