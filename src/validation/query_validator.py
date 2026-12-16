import re

from src.config import MIN_KNOWN_RATIO
from src.data_access import load_vocabulary


MACEDONIAN_LETTERS = "абвгдѓежзѕијклљмнњопрстќуфхцчџш"


def validate_query(query, allow_unknown=False):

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

    # Proverka za povtoruvanje na bukvi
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

    # Proverka na poznati i nepoznati zborovi
    if known_ratio < MIN_KNOWN_RATIO and not allow_unknown:

        return False, (
            "Внесот содржи премногу непознати зборови. "
            "Обидете се со поинаква формулација или "
            "дозволете пребарување со непознати зборови."
        )

    return True, ""