import pandas as pd
from src.validation.query_validator import validate_query

# Validni i nevalidni baranja
test_cases = [
    ("љубов семејство традиција", True),
    ("војна историја Македонија", True),
    ("природа живот среќа", True),
    ("пријателство детство", True),
    ("слобода татковина", True),
    ("осаменост и тага", True),
    ("романтична приказна", True),
    ("независност и припадност кон родната земја", True),
    ("жњшџфжњш", False),
    ("фффффффф", False),
    ("кртплмн", False),
    ("абвгдѓежз", False),
    ("xyzabc123", False),
    ("123456789", False),
    ("!!!???", False),

    # Novi test primeri
    ("семејни односи", True),
    ("љубов, пријателство и надеж", True),
    ("ЉУБОВ", True),
    ("  детство  ", True),
    ("македонска историја", True),
    ("смрт", True),
    ("крв", True),
    ("", False),
    ("   ", False),
    ("љљљљљљ", False),
    ("љубов123", False),
    ("hello world", False),
    ("шгфдшгфд", False),
    ("абракадабраxyz", False),
    ("жабрфола", False)
]

results = []

# Testiranje na sekoe baranje
for query, expected in test_cases:

    actual, message = validate_query(query)

    passed = actual == expected

    results.append({
        "query": query,
        "expected_valid": expected,
        "actual_valid": actual,
        "test_passed": passed,
        "message": message
    })

# Kreiranje tabela so rezultati
df = pd.DataFrame(results)

# Presmetuvanje na uspesnost
total_tests = len(df)
passed_tests = df["test_passed"].sum()
failed_tests = total_tests - passed_tests
accuracy = passed_tests / total_tests * 100

print("\n--- INPUT VALIDATION TEST RESULTS ---")

print(df.to_string(index=False))

print("\n--- SUMMARY ---")
print(f"Total tests: {total_tests}")
print(f"Passed tests: {passed_tests}")
print(f"Failed tests: {failed_tests}")
print(f"Validation accuracy: {accuracy:.2f}%")

# Prikazuvanje na neuspesnite testovi
print("\n--- FAILED TESTS ---")
print(
    df[df["test_passed"] == False].to_string(index=False)
)

# Zacuvuvanje na rezultatite
df.to_csv(
    "evaluation/results/input_validation_results.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nResults saved successfully!")