import re

# Makedonski bukvi i samoglaski
MACEDONIAN_LETTERS = "абвгдѓежзѕијклљмнњопрстќуфхцчџш"
VOWELS = "аеиоу"


def validate_query(query):

    # Otstranuvanje na prazni mesta
    query = query.strip().lower()

    # Proverka za prazen vnes
    if not query:
        return False, "Ве молиме внесете ги вашите интереси."

    # Proverka za dozvoleni znaci
    if not re.fullmatch(
        rf"[{MACEDONIAN_LETTERS}\s,.\-!?]+", query
    ):
        return False, "Ве молиме внесете текст на македонски јазик."

    # Izvlekuvanje na zborovite
    words = re.findall(
        rf"[{MACEDONIAN_LETTERS}]+", query
    )

    # Proverka dali ima zborovi
    if not words:
        return False, "Внесете најмалку еден збор."

    # Proverka za povtoruvanje na ista bukva
    for word in words:
        if re.search(r"(.)\1{3,}", word):
            return False, "Внесениот текст содржи невалидни зборови."

    # Proverka dali tekstot sodrzi samoglaski
    if not any(vowel in query for vowel in VOWELS):
        return False, "Внесете разбирлив текст."

    # Ako site proverki se uspesni
    return True, ""