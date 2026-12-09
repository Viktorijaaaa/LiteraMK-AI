# LiteraMK-AI – Week 8 Progress Report

**Course:** Introduction to Artificial Intelligence  
**Project:** AI Book Discovery and Recommendation System  
**Student:** Viktorija Ilievska  
**Teaching Week:** 8  
**Project Week:** 6  
**Date:** December 9, 2026

## 1. Weekly Objectives

The main objectives for this week were to improve input validation, extend the evaluation of the recommendation algorithms, introduce a structured human relevance assessment process, and investigate the language composition of the dataset.

## 2. Similarity Threshold Experiment

During the previous week, the semantic recommendation model returned recommendations even when the user entered meaningless Macedonian Cyrillic characters.

To investigate this problem, I tested 15 queries:

- 8 valid queries
- 7 invalid queries

The results showed that valid and invalid queries could receive similar cosine similarity scores.

| Similarity Threshold | Accuracy |
|---|---:|
| 0.830 | 66.67% |
| 0.840 | 86.67% |
| 0.850 | 86.67% |
| 0.855 | 86.67% |
| 0.860 | 80.00% |
| 0.865 | 80.00% |
| 0.870 | 86.67% |
| 0.880 | 46.67% |

No tested threshold could perfectly separate valid and invalid queries. Therefore, a fixed similarity threshold was not selected as the main input validation method.

## 3. Rule-Based Input Validation

The first validation approach used rule-based checks to identify invalid input.

The initial version was evaluated using 30 development test cases.

- Passed tests: 26
- Failed tests: 4
- Accuracy: 86.67%

Some meaningless words were accepted, while valid Macedonian words such as "смрт" and "крв" were incorrectly rejected.

These results demonstrated the limitations of simple character-based validation rules.

## 4. Vocabulary-Based Input Validation

To improve validation, a vocabulary was extracted from the existing book dataset.

The vocabulary generation process produced the following results:

| Metric | Result |
|---|---:|
| Books processed | 123 |
| Extracted word occurrences | 4,939,812 |
| Unique words | 210,055 |

The improved validator uses vocabulary information to distinguish meaningful input from unknown or meaningless words.

The second version passed all 30 development test cases.

## 5. Evaluation on Unseen Inputs

An additional set of 30 unseen inputs was used to evaluate both validation versions.

| Validation Method | Passed | Failed | Accuracy |
|---|---:|---:|---:|
| Version 1 – Rule-based | 22 | 8 | 73.33% |
| Version 2 – Vocabulary-based | 29 | 1 | 96.67% |

The improved validation method increased accuracy by approximately 23.33 percentage points on the unseen test set.

However, the valid Macedonian word "печалбарство" was incorrectly rejected. This demonstrates that vocabulary-based validation may reject meaningful words that are not represented in the dataset vocabulary.

## 6. Application Improvements

The improved input validator was integrated into the Streamlit application.

The application was tested with meaningful queries, meaningless Cyrillic input, and valid words without vowels.

The updated application successfully rejected previously problematic meaningless input and accepted the valid word "смрт".

The rejection of "печалбарство" remains a known limitation.

## 7. Extended Algorithm Evaluation

The evaluation dataset was expanded to 15 search queries covering different literary themes and emotions.

Three recommendation methods were evaluated:

- Ranked Keyword Baseline
- TF-IDF with Cosine Similarity
- Semantic Embeddings

Each method generated five recommendations per query.

| Metric | Result |
|---|---:|
| Search queries | 15 |
| Recommendation methods | 3 |
| Recommendations per query and method | 5 |
| Total recommendations | 225 |

### Average Response Time

| Method | Average Response Time |
|---|---:|
| Ranked Keyword Baseline | 0.105314 seconds |
| TF-IDF | 0.041348 seconds |
| Semantic Embeddings | 0.065929 seconds |

TF-IDF achieved the lowest average response time in this experiment.

The measurements exclude model initialization time.

## 8. Human Relevance Evaluation Tool

A separate Streamlit application was developed to support structured relevance assessment.

The application provides:

- Search query information
- Book title, author, and genre
- Text excerpts from different positions in the book
- Keyword search inside the book
- Relevance assessment options
- Written explanations
- Progress tracking
- CSV-based result storage

The 225 recommendations were reduced to 212 unique query-book assessment cases by removing duplicate recommendations for the same query.

The recommendation method is not displayed during assessment to reduce model-related bias.

## 9. Relevance Assessment Results

A detailed relevance assessment was conducted for the query:

"осаменост и тага" – "loneliness and sadness"

A total of 14 unique books were reviewed using selected text excerpts and AI-assisted human judgment.

| Assessment | Number of Books |
|---|---:|
| Relevant | 9 |
| Not relevant | 3 |
| Unsure | 2 |
| Total | 14 |

The uncertain assessments were preserved rather than being assigned unsupported binary labels.

## 10. Precision@5 Results

Minimum and maximum Precision@5 values were calculated to account for uncertain assessments.

| Method | Relevant | Not Relevant | Unsure | Precision@5 |
|---|---:|---:|---:|---:|
| Ranked Keyword Baseline | 2 | 2 | 1 | 40–60% |
| TF-IDF | 4 | 0 | 1 | 80–100% |
| Semantic Embeddings | 4 | 1 | 0 | 80% |

Both TF-IDF and semantic embeddings performed better than the keyword baseline for this particular query.

However, the results cannot establish overall superiority because detailed relevance assessment was completed for only one of the 15 extended evaluation queries.

The assessment was AI-assisted and should not be considered fully independent human evaluation.

## 11. Paraphrased Query Evaluation

Previous experiments measured recommendation overlap between original and paraphrased queries.

| Method | Average Overlap@5 |
|---|---:|
| Ranked Keyword Baseline | 12% |
| TF-IDF | 16% |
| Semantic Embeddings | 24% |

This week, an additional relevance evaluation tool was prepared for the following query pair:

**Original query:** слобода татковина

**Paraphrased query:** независност и припадност кон родната земја

The experiment contains 15 recommendations and 14 unique assessment cases.

The assessment interface was successfully implemented and launched. However, the relevance assessments have not yet been completed.

Overlap@5 measures recommendation consistency, while Precision@5 measures recommendation relevance. These metrics should not be interpreted as equivalent.

## 12. Dataset Script Analysis

An automated script analysis was performed on all 123 books.

| Script Category | Books | Percentage |
|---|---:|---:|
| Mostly Cyrillic | 98 | 79.67% |
| Mostly Latin | 25 | 20.33% |
| Total | 123 | 100% |

The Latin-script book titles appear to include 19 Albanian and 6 Turkish titles.

This is a preliminary observation based on titles and script distribution. It is not a confirmed language classification.

The current dataset was preserved to maintain consistency with previously generated embeddings and evaluation results.

Language verification and filtering remain future improvements.

## 13. Responsible AI and Dataset Usage

The dataset was obtained from the provided course resources.

Its redistribution license has not yet been verified. Original book texts and processed datasets should not be publicly distributed without appropriate permission.

AI assistance was used during implementation, debugging, experiment design, interpretation of results, and relevance assessment.

Uncertain results and known limitations are documented to avoid unsupported claims about system performance.

## 14. Current Limitations

- Vocabulary-based validation may reject valid but uncommon words.
- Cosine similarity scores do not directly represent recommendation accuracy.
- Detailed relevance assessment covers only one extended evaluation query.
- Relevance judgments are subjective and AI-assisted.
- Selected text excerpts may not represent the complete content of a book.
- Paraphrased recommendation relevance assessment remains incomplete.
- The dataset contains multiple writing scripts.
- Exact book languages and redistribution permissions remain unverified.

## 15. Plan for Next Week

The next development phase will focus on:

1. Improving vocabulary-based validation for uncommon Macedonian words.
2. Extending relevance assessment to additional queries.
3. Completing paraphrased query relevance evaluation.
4. Obtaining independent human assessments where possible.
5. Verifying the languages represented in the dataset.
6. Investigating language-based recommendation filtering.
7. Clarifying dataset usage and redistribution permissions.
8. Improving the final project documentation and evaluation.

## 16. Conclusion

This week, LiteraMK-AI was improved through vocabulary-based input validation, extended algorithm testing, structured relevance assessment, and dataset analysis.

The improved input validator achieved 96.67% accuracy on 30 unseen input test cases.

The extended evaluation generated 225 recommendations across three methods. A detailed assessment of one additional query showed that TF-IDF and semantic embeddings performed better than the ranked keyword baseline for that query.

The project now provides a more structured and transparent approach to recommendation evaluation, while clearly identifying the limitations that require further investigation.