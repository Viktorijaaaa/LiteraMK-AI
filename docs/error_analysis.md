# Error Analysis – LiteraMK-AI

## 1. Purpose

The purpose of error analysis is to identify incorrect recommendations, technical problems, algorithm limitations, and unexpected system behavior.

This analysis helps identify areas where the recommendation system can be improved.

## 2. Ranked Keyword Baseline Limitations

The keyword baseline ranks literary works according to the number of matching keywords.

### Identified Problems

- It does not understand the meaning of words.
- It cannot recognize synonyms without direct word matches.
- Longer books may contain more matching keywords.
- A matching word does not necessarily represent the main theme of a book.
- Multiple books can receive the same matching score.

### Possible Improvements

- Introduce Macedonian stop-word removal.
- Improve word matching and text preprocessing.
- Apply more advanced ranking techniques.

## 3. TF-IDF Limitations

TF-IDF identifies important words and compares textual representations using cosine similarity.

### Identified Problems

- The method depends on vocabulary overlap.
- Words with similar meanings may have different numerical representations.
- Different grammatical forms can affect matching.
- Representing an entire book with one vector may reduce the importance of specific themes.

### Possible Improvements

- Introduce Macedonian lemmatization.
- Investigate character n-grams.
- Explore semantic text representations.

Semantic embeddings were introduced as an additional recommendation method to investigate these limitations.

## 4. Semantic Embedding Limitations

The semantic model uses pretrained multilingual text representations to identify contextual similarities.

### Identified Problems

- The model can generate recommendations for meaningless input.
- High similarity scores do not guarantee relevant recommendations.
- The model was not specifically trained or fine-tuned for Macedonian literature in this project.
- Longer books may have more opportunities to contain highly similar chunks.
- Overlapping chunks may contain repeated information.
- The three highest-scoring chunks may not represent the main theme of an entire book.

### Possible Improvements

- Investigate a calibrated similarity threshold.
- Improve query validation.
- Compare different chunk sizes and aggregation methods.
- Expand the evaluation dataset.
- Conduct independent human relevance assessment.

## 5. Incorrect Recommendation Examples

During the comparative evaluation, each method returned one recommendation that was provisionally classified as irrelevant.

| Method | Query | Literary Work | Identified Problem |
|---|---|---|---|
| Baseline | природа живот среќа | Калеш Анѓа | Keyword matches did not demonstrate sufficient thematic relevance in the reviewed excerpts. |
| TF-IDF | природа живот среќа | Кодот на македонската книжевна историја | The reviewed content mainly focused on literary history rather than the requested themes. |
| Semantic | слобода татковина | Раскази за деца | The reviewed excerpts did not demonstrate a sufficiently strong connection to the requested themes. |

These classifications are preliminary and were assigned with AI assistance. Independent human verification is required.

## 6. Unexpected Input Analysis

### Test Case

**Input:** жњшџфжњш

**Selected method:** Semantic Embeddings

**Expected result:** The system should reject meaningless input or display an appropriate warning.

**Actual result:** The system returned five recommendations.

**Response time:** 0.0986 seconds.

**Highest similarity score:** 0.8623.

**Test status:** FAIL.

### Cause

The current input validation checks whether the input contains Cyrillic characters.

It does not determine whether the entered text contains meaningful Macedonian words.

The semantic model converts the input into a numerical vector and returns the highest-ranked literary works without applying a minimum relevance threshold.

### Proposed Solution

Future improvements should include better input validation and an experimentally calibrated similarity threshold.

A threshold should not be selected arbitrarily because even meaningless input can receive relatively high similarity scores.

## 7. Technical Problems and Solutions

| Problem | Cause | Implemented Solution | Status |
|---|---|---|---|
| PyTorch installation timeout | Network download timeout | Increased timeout and retry settings | Resolved |
| Long literary texts | Model input limit of 512 tokens | Text chunking with overlapping sections | Resolved for current dataset |
| Slow embedding generation | Processing 48,941 text chunks on CPU | Offline generation and local storage | Resolved |
| Repeated model loading | Model initialization overhead | Streamlit resource caching for the semantic model | Implemented |
| Meaningless Cyrillic input | Limited input validation | Improved validation planned | Unresolved |

## 8. Embedding Generation Performance

The initial benchmark used 100 text chunks.

The estimated total embedding generation time was approximately 51.51 minutes.

The actual embedding generation time was 88.65 minutes.

The difference demonstrates that a small benchmark does not always accurately predict the processing time of a complete dataset.

The generated embeddings are stored locally and reused during recommendation generation.

## 9. Dataset Limitations

The current dataset contains 123 literary works.

The following limitations were identified:

- Limited dataset size.
- Unequal representation of literary genres.
- Unverified dataset licensing and usage rights.
- Some literary works have non-Macedonian titles.
- The language of all literary texts has not been independently verified.

The presence of non-Macedonian titles does not necessarily mean that the works are outside Macedonian literature. Their language and relationship to the project scope require further investigation.

## 10. Evaluation Limitations

All three recommendation methods achieved a preliminary Average Precision@5 of 96%.

However, these results must be interpreted carefully because:

- Only five original queries were evaluated for relevance.
- Relevance labels were assigned with AI assistance.
- Different excerpt selection methods were used.
- Independent human assessment has not been completed.
- Recommendation overlap does not measure recommendation relevance.
- Similarity scores are not calibrated probabilities.

## 11. Error Analysis Evidence

Relevant screenshots include:

- `21_final_model_comparison.png`
- `23_paraphrased_query_metrics.png`
- `28_empty_input_validation.png`
- `29_invalid_input_validation.png`
- `30_unexpected_input_limitation.png`

The experimental results are also stored in the `tests` directory.

## 12. Conclusion

The error analysis demonstrates that the current prototype successfully generates recommendations using three different methods.

However, meaningful input validation, recommendation relevance, dataset verification, and semantic similarity calibration require further improvement.

Identifying and documenting these limitations is an important part of developing a reliable AI recommendation system.

---

## Week 8 – Error Analysis

| Identified Problem | Implemented Solution | Current Status |
|---|---|---|
| Meaningless Cyrillic input returned recommendations | Vocabulary-based input validation | Improved |
| Valid words without vowels were rejected | Improved validation rules | Resolved for tested examples |
| Valid and invalid queries received similar cosine similarity scores | Evaluated multiple similarity thresholds | Threshold-only approach rejected |
| Uncommon valid words may be rejected | Identified vocabulary coverage limitation | Unresolved |
| Uncertain book relevance | Introduced an Unsure assessment option | Implemented |
| Limited relevance evaluation | Extended evaluation to 15 queries and prepared a review interface | Partially completed |
| Multiple writing scripts in the dataset | Automated script distribution analysis | Identified |

### Remaining Validation Error

The valid Macedonian word "печалбарство" was rejected by the vocabulary-based validator.

This demonstrates that vocabulary membership alone cannot guarantee correct identification of meaningful input.

### Recommendation Errors

For the query "осаменост и тага", the keyword baseline returned two confirmed irrelevant recommendations, while semantic embeddings returned one confirmed irrelevant recommendation.

TF-IDF returned four confirmed relevant recommendations and one uncertain recommendation.

### Future Improvements

- Improve vocabulary coverage.
- Investigate morphological processing.
- Extend independent relevance assessment.
- Verify book languages and investigate language filtering.
- Complete paraphrased recommendation relevance evaluation.