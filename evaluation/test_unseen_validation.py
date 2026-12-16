import pandas as pd
from src.validation.query_validator import validate_query
from evaluation.input_validator_v1 import validate_query as validate_v1

# Novi validni i nevalidni primeri
test_cases = [

    # Validni baranja
    ("семејни тајни", True),
    ("загуба и надеж", True),
    ("живот на село", True),
    ("борба за правда", True),
    ("детски спомени", True),
    ("љубовна трагедија", True),
    ("човечки судбини", True),
    ("страв и храброст", True),
    ("печалбарство", True),
    ("тага, болка и осаменост", True),
    ("СРЕЌА", True),
    ("  вистинско пријателство  ", True),
    ("црн", True),
    ("врв", True),
    ("психолошки роман", True),

    # Nevalidni baranja
    ("фжњтрш", False),
    ("аааааааа", False),
    ("кљмшџф", False),
    ("зупрафолек", False),
    ("брашмолука", False),
    ("трзапулек", False),
    ("шлапурдекс", False),
    ("987654321", False),
    ("@@@###", False),
    ("randomtext", False),
    ("љубовabc", False),
    ("семејство2026", False),
    ("...", False),
    ("љубов зупрафолек брашмолука", False),
    ("зупрафолек и брашмолука", False)
]

results = []

# Sporedba na dvete verzii
for query, expected in test_cases:

    actual_v1, message_v1 = validate_v1(query)
    actual_v2, message_v2 = validate_query(query)

    results.append({
        "query": query,
        "expected_valid": expected,
        "v1_actual": actual_v1,
        "v2_actual": actual_v2,
        "v1_passed": actual_v1 == expected,
        "v2_passed": actual_v2 == expected,
        "v2_message": message_v2
    })

df = pd.DataFrame(results)

# Presmetuvanje na rezultatite
total = len(df)

v1_passed = df["v1_passed"].sum()
v2_passed = df["v2_passed"].sum()

v1_accuracy = v1_passed / total * 100
v2_accuracy = v2_passed / total * 100

print("\n--- UNSEEN VALIDATION TESTS ---")
print(df.to_string(index=False))

print("\n--- VERSION 1 RESULTS ---")
print(f"Total tests: {total}")
print(f"Passed tests: {v1_passed}")
print(f"Failed tests: {total - v1_passed}")
print(f"Accuracy: {v1_accuracy:.2f}%")

print("\n--- VERSION 2 RESULTS ---")
print(f"Total tests: {total}")
print(f"Passed tests: {v2_passed}")
print(f"Failed tests: {total - v2_passed}")
print(f"Accuracy: {v2_accuracy:.2f}%")

print("\n--- IMPROVEMENT ---")
print(
    f"Improvement: "
    f"{v2_accuracy - v1_accuracy:.2f} percentage points"
)

print("\n--- VERSION 2 FAILED TESTS ---")
print(
    df[df["v2_passed"] == False].to_string(index=False)
)

# Zacuvuvanje na rezultatite
df.to_csv(
    "evaluation/results/unseen_validation_results.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nResults saved successfully!")