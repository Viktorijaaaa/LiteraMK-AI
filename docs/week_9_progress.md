# Week 9 – Project Progress

## 1. Architecture Refactoring

The project architecture was reorganized following
the professor's feedback.

The application is now divided into separate layers
for configuration, data access, recommendation
algorithms, input validation, and recommendation services.

Evaluation scripts and data preparation scripts
were moved into separate directories.

## 2. Regression Testing

Eight automated tests were executed successfully.

- Total tests: 8
- Passed: 8
- Failed: 0
- Execution time: 37.721 seconds

The tests cover dataset integrity, recommendation
rankings, service functionality, input validation,
and unknown-word handling.

## 3. Unknown-Word Handling

The system now allows users to explicitly confirm
searches containing unknown Macedonian words.

Numeric input and repeated-letter input are still
rejected in the tested cases.

This improvement reduces unnecessary rejection of
uncommon words, but does not guarantee that every
accepted query is meaningful.

## 4. Dataset Language Identification

Automatic language identification was performed
on all 123 literary works using py3langid.

| Language | Books | Percentage |
|---|---:|---:|
| Macedonian | 98 | 79.67% |
| Albanian | 19 | 15.45% |
| Turkish | 6 | 4.88% |
| Total | 123 | 100% |

Three text samples were analyzed per book.

All three language predictions agreed for each book.
The predictions have not been independently verified.

The dataset source was investigated, but redistribution
permissions remain unconfirmed.

## 5. Paraphrased Query Relevance Evaluation

The paraphrased query evaluation included 15
recommendations across three algorithms,
representing 14 unique book-query pairs.

- Relevant: 8
- Not relevant: 4
- Unsure: 2

| Model | Relevant | Not relevant | Unsure | Precision@5 |
|---|---:|---:|---:|---:|
| Baseline | 2 | 1 | 2 | 40-80% |
| TF-IDF | 3 | 2 | 0 | 60% |
| Semantic | 4 | 1 | 0 | 80% |

The semantic model produced the highest number
of confirmed relevant recommendations for this query.

The evaluation was conducted with AI assistance
and represents a single paraphrased query.

## 6. Limitations and Future Work

- Conduct independent human relevance assessments.
- Verify dataset licensing and redistribution rights.
- Manually verify language identification results.
- Evaluate additional paraphrased queries.
- Investigate multilingual recommendation performance.

## 7. Conclusion

Week 9 focused on improving code organization,
maintainability, input validation, dataset understanding,
and recommendation evaluation.

All eight automated tests passed successfully.