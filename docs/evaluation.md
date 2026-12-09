# Evaluation – LiteraMK-AI

## 1. Evaluation Objectives

The purpose of the evaluation is to compare the effectiveness, response time, and recommendation consistency of three methods:

- Ranked Keyword Baseline
- TF-IDF with Cosine Similarity
- Semantic Embeddings

The evaluation investigates whether semantic embeddings can improve recommendation consistency when users express similar interests using different words.

## 2. Evaluation Dataset

The system contains 123 literary works and 48,941 text chunks.

Five original queries were selected for the comparative evaluation:

| ID | Query |
|---|---|
| 1 | љубов семејство традиција |
| 2 | војна историја Македонија |
| 3 | природа живот среќа |
| 4 | пријателство детство |
| 5 | слобода татковина |

Each method returned five recommendations per query.

A total of 75 recommendations were evaluated.

## 3. Evaluation Metrics

### 3.1 Precision@5

Precision@5 measures how many of the first five recommendations are relevant to the user's interests.

Formula:

`Precision@5 = Number of relevant recommendations / 5`

Average Precision@5 is calculated as the arithmetic mean of Precision@5 across all five queries.

A recommendation was considered relevant if the reviewed text excerpts demonstrated a meaningful connection to at least one of the requested themes.

The relevance labels were assigned with AI assistance and are preliminary. Independent human assessment is still required.

### 3.2 Response Time

Response time measures how long the recommendation function takes to generate results.

Formula:

`Response Time = End Time - Start Time`

The Python `time.perf_counter()` function was used to measure execution time.

Initial model loading and offline embedding generation are excluded from query response time.

### 3.3 Recommendation Overlap@5

Recommendation Overlap@5 measures how many literary works remain in the top five recommendations when the original query is paraphrased.

Formula:

`Overlap@5 = |Original Recommendations ∩ Paraphrased Recommendations| / 5`

A higher overlap indicates greater recommendation consistency. However, it does not necessarily indicate higher relevance or recommendation quality.

## 4. Precision@5 Results

| Query | Baseline | TF-IDF | Semantic |
|---|---:|---:|---:|
| Love, family, tradition | 100% | 100% | 100% |
| War, history, Macedonia | 100% | 100% | 100% |
| Nature, life, happiness | 80% | 80% | 100% |
| Friendship, childhood | 100% | 100% | 100% |
| Freedom, homeland | 100% | 100% | 80% |
| Average Precision@5 | 96% | 96% | 96% |

Each method achieved 24 relevant recommendations out of 25 according to the preliminary relevance labels.

The results do not establish that one method has higher overall relevance than the others.

## 5. Response Time Results

| Method | Average Response Time |
|---|---:|
| Ranked Keyword Baseline | 0.103785 s |
| TF-IDF | 0.037098 s |
| Semantic Embeddings | 0.058774 s |

TF-IDF achieved the fastest average response time in this experiment.

The semantic model also provided fast recommendations because the book embeddings were generated and stored in advance.

The response times represent measurements from the local testing environment and may differ on other hardware.

## 6. Paraphrased Query Evaluation

Five paraphrased queries were used to investigate recommendation consistency.

| Original Query | Paraphrased Query |
|---|---|
| љубов семејство традиција | чувства меѓу блиските и наследени обичаи |
| војна историја Македонија | вооружени конфликти и минатото на нашата земја |
| природа живот среќа | убавината на околината и радоста на постоењето |
| пријателство детство | другарување и спомени од најраните години |
| слобода татковина | независност и припадност кон родната земја |

## 7. Recommendation Overlap Results

| Query | Baseline | TF-IDF | Semantic |
|---|---:|---:|---:|
| Love, family, tradition | 0% | 0% | 20% |
| War, history, Macedonia | 20% | 20% | 40% |
| Nature, life, happiness | 20% | 40% | 0% |
| Friendship, childhood | 20% | 20% | 20% |
| Freedom, homeland | 0% | 0% | 40% |
| Average Overlap@5 | 12% | 16% | 24% |

The semantic model achieved the highest average recommendation overlap.

However, TF-IDF performed better for the nature, life, and happiness query. This demonstrates that semantic embeddings do not always produce more consistent recommendations.

The relevance of the 75 paraphrased recommendations has not yet been evaluated.

## 8. Paraphrased Query Response Time

| Method | Average Response Time |
|---|---:|
| Ranked Keyword Baseline | 0.219688 s |
| TF-IDF | 0.036835 s |
| Semantic Embeddings | 0.055130 s |

The keyword baseline required more processing time for the longer queries.

TF-IDF and Semantic Embeddings maintained relatively stable response times during the experiment.

## 9. Functional Testing

| ID | Test | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| T01 | Ranked Baseline | Five recommendations | Five recommendations in 0.1470 s | PASS |
| T02 | TF-IDF | Five ranked recommendations | Five recommendations in 0.0675 s | PASS |
| T03 | Semantic Embeddings | Five semantic recommendations | Five recommendations in 0.0982 s | PASS |
| T04 | Paraphrased Query | Generate recommendations | Five recommendations in 0.1199 s | PASS |
| T05 | Empty Input | Display warning | Warning displayed | PASS |
| T06 | Invalid Input: xyzabc123 | Display warning | Warning displayed | PASS |
| T07 | Meaningless Cyrillic Input | Reject meaningless input | Five recommendations in 0.0986 s | FAIL |

Total tests: 7

Passed tests: 6

Failed tests: 1

Functional test pass rate: 85.71%

## 10. Final Model Comparison

| Metric | Baseline | TF-IDF | Semantic |
|---|---:|---:|---:|
| Preliminary Precision@5 | 96% | 96% | 96% |
| Original Query Response Time | 0.103785 s | 0.037098 s | 0.058774 s |
| Paraphrased Query Response Time | 0.219688 s | 0.036835 s | 0.055130 s |
| Average Overlap@5 | 12% | 16% | 24% |

## 11. Interpretation of Results

The keyword baseline provides a simple reference method without requiring a pretrained language model.

TF-IDF provides efficient recommendations based on word importance and textual similarity.

Semantic Embeddings provide an alternative approach based on learned text representations. The semantic model achieved the highest average recommendation overlap when the wording of the queries changed.

However, the results do not prove that semantic recommendations are always more relevant.

## 12. Evaluation Limitations

- Only five original and five paraphrased queries were tested.
- Relevance labels were assigned with AI assistance.
- Independent human relevance assessment has not been completed.
- Different excerpt selection methods were used during relevance assessment.
- The relevance criterion requires a meaningful connection to at least one requested theme.
- Recommendation overlap measures consistency rather than relevance.
- Response times were measured in a single local environment.
- The semantic model does not currently reject meaningless Cyrillic input.
- Similarity scores are not calibrated probabilities.
- The language and licensing information of the dataset require further verification.

## 13. Evaluation Evidence

The following files contain the experimental results:

- `tests/all_models_comparison.csv`
- `tests/all_models_summary.csv`
- `tests/all_models_precision.csv`
- `tests/paraphrased_results.csv`
- `tests/paraphrased_query_metrics.csv`
- `tests/paraphrased_summary.csv`

Additional screenshots are stored in the `docs/evidence` directory.

## 14. Future Evaluation

Future evaluation should include:

- A larger and more diverse set of queries.
- Independent human relevance assessment.
- Consistent evidence selection for all methods.
- Relevance evaluation of paraphrased recommendations.
- Additional testing of meaningless and unrelated queries.
- Investigation of an appropriate similarity threshold.
- Repeated response time measurements.

## 15. Conclusion

The evaluation demonstrates that all three recommendation methods are functional.

TF-IDF achieved the fastest response time, while Semantic Embeddings achieved the highest average recommendation consistency in the paraphrased query experiment.

The current results are promising but preliminary. Further testing is required before making general conclusions about recommendation quality.

---

## Week 8 – Extended Evaluation

### Similarity Threshold Testing

A total of 15 queries were tested, including 8 valid and 7 invalid inputs. Valid and invalid queries received overlapping cosine similarity scores. The highest observed classification accuracy among the tested thresholds was 86.67%.

A fixed similarity threshold was therefore not selected as the main input validation method.

### Input Validation Evaluation

| Test Set | Rule-Based V1 | Vocabulary-Based V2 |
|---|---:|---:|
| Development set (30 cases) | 86.67% | 100% |
| Unseen set (30 cases) | 73.33% | 96.67% |

The vocabulary-based validator demonstrated improved performance on the unseen test set. However, uncommon valid words such as "печалбарство" may still be rejected.

### Extended Recommendation Evaluation

The extended experiment included 15 queries, three recommendation methods, and 225 recommendations.

| Model | Average Response Time (seconds) |
|---|---:|
| Ranked Keyword Baseline | 0.105314 |
| TF-IDF | 0.041348 |
| Semantic Embeddings | 0.065929 |

Model initialization time was excluded.

### Human Relevance Assessment

Duplicate query-book pairs were removed, resulting in 212 unique assessment cases.

For the query "осаменост и тага", 14 unique books were reviewed:

- Relevant: 9
- Not relevant: 3
- Unsure: 2

The assessment was based on selected book excerpts and AI-assisted human judgment.

### Precision@5 with Uncertain Assessments

Minimum Precision@5 = Relevant recommendations / 5

Maximum Precision@5 = (Relevant + Unsure recommendations) / 5

| Model | Minimum Precision@5 | Maximum Precision@5 |
|---|---:|---:|
| Ranked Keyword Baseline | 40% | 60% |
| TF-IDF | 80% | 100% |
| Semantic Embeddings | 80% | 80% |

These results apply only to the selected query and do not represent overall performance across all 15 queries.

### Paraphrased Query Relevance

A separate evaluation interface was prepared for 14 unique assessment cases related to the paraphrased query "независност и припадност кон родната земја".

The interface is functional, but relevance assessment remains pending.

### Evaluation Limitations

- Limited number of completed relevance assessments.
- Subjective and AI-assisted relevance judgments.
- Uncertain assessments preserved without forced classification.
- Selected excerpts may not represent complete book content.
- Recommendation overlap does not necessarily indicate relevance.