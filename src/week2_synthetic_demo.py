
import pandas as pd
from pathlib import Path

# Posebna papka za Week 2 materijalite
output = Path("week2_submission")
output.mkdir(exist_ok=True)

# Sinteticki podatoci - izmisleni knigi i avtori
data = [
    ["S01", "Патот до домот", "Автор А", "Проза", 2020,
     "Приказна за љубов и семејство."],

    ["S02", "Зелената долина", "Автор Б", "Поезија", 2021,
     "Песни за природата и планините."],

    ["S03", "Срце од хартија", "Автор В", "Проза", 2022,
     "Роман за љубов и пријателство."],

    ["S04", "Патот до слободата", "Автор Г", "Драма", 2023,
     "Приказна за слобода и татковина."],

    ["S05", "Детски спомени", "Автор Д", "Проза", 2024,
     "Спомени од детството и семејството."],

    ["S06", "Тивка ноќ", "Автор Ѓ", "Поезија", 2025,
     "Песни за осаменост и тага."]
]

columns = [
    "code", "title", "author",
    "genre", "year", "text"
]

df = pd.DataFrame(data, columns=columns)

# Preprocessing
df["text"] = (
    df["text"]
    .str.lower()
    .str.replace(r"\s+", " ", regex=True)
    .str.strip()
)

df["word_count"] = df["text"].str.split().str.len()
df["source_files"] = df["code"] + "_synthetic.txt"

# Zacuvuvanje na sintetickiot dataset
df.to_csv(
    output / "Week2_Synthetic_Dataset.csv",
    index=False,
    encoding="utf-8-sig"
)

# Data dictionary
schema = [
    ["code", "String", "Unique book identifier"],
    ["title", "String", "Book title"],
    ["author", "String", "Book author"],
    ["genre", "String", "Literary genre"],
    ["year", "Integer", "Publication year"],
    ["text", "String", "Book content"],
    ["word_count", "Integer", "Number of words"],
    ["source_files", "String", "Source file identifier"]
]

pd.DataFrame(
    schema,
    columns=["field", "data_type", "description"]
).to_csv(
    output / "Week2_Data_Schema.csv",
    index=False,
    encoding="utf-8-sig"
)

# Non-AI baseline - istite pravila od baseline.py
def baseline(dataset, keyword):

    keyword = keyword.strip().lower()

    if not keyword:
        return dataset.iloc[0:0]

    return dataset[
        dataset["text"].str.contains(
            keyword,
            case=False,
            regex=False,
            na=False
        )
    ]

# Prikazuvanje na strukturata
print("\n--- SYNTHETIC DATASET ---")
print("Dataset shape:", df.shape)

print(
    df[["code", "title", "author", "genre",
        "year", "word_count"]].to_string(index=False)
)

print("\n--- BASELINE OUTPUT ---")
print("Search keyword: љубов")

results = baseline(df, "љубов")

print("Matching books:", len(results))

print(
    results[["title", "author", "genre"]]
    .head(10)
    .to_string(index=False)
)

# Test log
test_log = []

def record_test(test_id, description, expected, actual):

    status = "PASS" if expected == actual else "FAIL"

    test_log.append({
        "test_id": test_id,
        "description": description,
        "expected_result": str(expected),
        "actual_result": str(actual),
        "status": status
    })

# T01 - Normalen slucaj
record_test(
    "T01",
    "Normal keyword search",
    ["S01", "S03"],
    baseline(df, "љубов")["code"].tolist()
)

# T02 - Prazna baza
record_test(
    "T02",
    "Empty dataset",
    [],
    baseline(df.iloc[0:0], "љубов")["code"].tolist()
)

# T03 - Detekcija na duplikati
duplicate_df = pd.concat(
    [df, df.iloc[[0]]],
    ignore_index=True
)

record_test(
    "T03",
    "Duplicate code detection",
    1,
    int(duplicate_df["code"].duplicated().sum())
)

# T04 - Golemi bukvi
record_test(
    "T04",
    "Uppercase keyword",
    ["S01", "S03"],
    baseline(df, "ЉУБОВ")["code"].tolist()
)

# T05 - Zbor bez rezultati
record_test(
    "T05",
    "Unknown keyword",
    [],
    baseline(df, "роботика")["code"].tolist()
)

# T06 - Tekst sto nedostasuva
missing_df = df.copy()
missing_df.loc[0, "text"] = None

record_test(
    "T06",
    "Missing book content",
    ["S03"],
    baseline(missing_df, "љубов")["code"].tolist()
)

# T07 - Prazen vnes
record_test(
    "T07",
    "Empty user input",
    [],
    baseline(df, "   ")["code"].tolist()
)

# Zacuvuvanje na test rezultatite
log = pd.DataFrame(test_log)

log.to_csv(
    output / "Week2_Test_Log.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n--- TEST LOG ---")
print(log.to_string(index=False))

print("\n--- TEST SUMMARY ---")
print("Total tests:", len(log))
print("Passed:", (log["status"] == "PASS").sum())
print("Failed:", (log["status"] == "FAIL").sum())

print("\nFiles saved in:", output)
