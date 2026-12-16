import pandas as pd
from src.recommenders.semantic import recommend_semantic

# Validni i nevalidni baranja za testiranje
test_queries = [
    ("љубов семејство традиција", "valid"),
    ("војна историја Македонија", "valid"),
    ("природа живот среќа", "valid"),
    ("пријателство детство", "valid"),
    ("слобода татковина", "valid"),
    ("осаменост и тага", "valid"),
    ("романтична приказна", "valid"),
    ("независност и припадност кон родната земја", "valid"),
    ("жњшџфжњш", "invalid"),
    ("фффффффф", "invalid"),
    ("кртплмн", "invalid"),
    ("абвгдѓежз", "invalid"),
    ("xyzabc123", "invalid"),
    ("123456789", "invalid"),
    ("!!!???", "invalid")
]

results = []

# Generiranje preporaki za sekoe baranje
for query, query_type in test_queries:

    recommendations = recommend_semantic(query)

    if not recommendations.empty:
        top_score = recommendations["similarity_score"].max()
        average_score = recommendations["similarity_score"].mean()
    else:
        top_score = 0
        average_score = 0

    results.append({
        "query": query,
        "query_type": query_type,
        "top_score": top_score,
        "average_score": average_score,
        "recommendation_count": len(recommendations)
    })

    print(f"\nQuery: {query}")
    print(f"Type: {query_type}")
    print(f"Top score: {top_score:.4f}")
    print(f"Average score: {average_score:.4f}")

# Zacuvuvanje na rezultatite
df = pd.DataFrame(results)

df.to_csv(
    "evaluation/results/similarity_threshold_results.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n--- FINAL RESULTS ---")
print(df.to_string(index=False))

print("\nResults saved successfully!")