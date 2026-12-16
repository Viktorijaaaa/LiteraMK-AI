import pandas as pd

# Vcituvanje na covekovite procenki
df = pd.read_csv("evaluation/results/human_relevance_review.csv")

# Izbor na sestoto baranje
review = df[df["query_id"] == 6]

# Broenje na procenkite
total = len(review)
relevant = (review["relevant"] == 1).sum()
not_relevant = (review["relevant"] == 0).sum()
pending = total - relevant - not_relevant

print("\n--- HUMAN EVALUATION STATUS ---")
print("Query: осаменост и тага")
print(f"Total cases: {total}")
print(f"Relevant: {relevant}")
print(f"Not relevant: {not_relevant}")
print(f"Pending or unsure: {pending}")

print("\n--- SAVED ASSESSMENTS ---")
print(
    review[
        ["review_id", "title", "relevant", "reason"]
    ].to_string(index=False)
)