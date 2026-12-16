## Week 7 – Architecture and Algorithm Decisions

### Decision 1: Ranked Keyword Baseline

**Decision:** Improve the original keyword baseline by introducing keyword-based ranking.

**Reason:** A ranked baseline provides a fairer comparison with the AI recommendation methods.

**Result:** The system returns up to five literary works ranked by the number of matching keywords.

### Decision 2: Semantic Embeddings

**Decision:** Introduce the pretrained `intfloat/multilingual-e5-small` model.

**Reason:** TF-IDF depends on vocabulary overlap and has limited ability to recognize similar meanings expressed using different words.

**Result:** The system supports an additional semantic recommendation method using 384-dimensional embeddings.

### Decision 3: Text Chunking

**Decision:** Divide literary texts into chunks of 150 words with an overlap of 30 words.

**Reason:** Complete literary works exceed the model's input limit of 512 tokens. Overlapping chunks help preserve context between consecutive sections.

**Result:** A total of 48,941 text chunks were generated from 123 literary works.

### Decision 4: Offline Embedding Generation

**Decision:** Generate and store all literary text embeddings before user interaction.

**Reason:** Generating embeddings for the complete dataset during every query would require significant processing time.

**Result:** The embeddings were generated in 88.65 minutes and saved locally for reuse.

### Decision 5: Top Three Chunk Aggregation

**Decision:** Calculate the final book score using the average similarity of its three highest-scoring chunks.

**Reason:** Using multiple chunks reduces dependence on a single text section.

**Limitation:** This aggregation strategy is a design choice and has not yet been compared with alternative aggregation methods.

### Decision 6: Three-Method Comparison

**Decision:** Maintain all three recommendation methods.

**Reason:** Comparing the methods allows the project to investigate their strengths, weaknesses, and computational performance.

**Result:** All three methods achieved a preliminary Precision@5 of 96%.

### Decision 7: Paraphrased Query Testing

**Decision:** Introduce five paraphrased queries.

**Reason:** Evaluate recommendation consistency when similar interests are expressed using different words.

**Result:** The semantic model achieved the highest average recommendation overlap of 24%, compared to 16% for TF-IDF and 12% for the baseline.

### Decision 8: User Interface Method Selection

**Decision:** Allow users to select the recommendation method directly in the Streamlit interface.

**Reason:** Users can compare the results of different recommendation approaches.

**Result:** All three methods were successfully integrated and tested.

### Decision 9: Similarity Threshold

**Decision:** Do not introduce an arbitrary semantic similarity threshold at this stage.

**Reason:** Meaningless input can also receive high similarity scores. A reliable threshold requires additional experiments.

**Status:** Planned for future improvement.

### Decision 10: Dataset Storage

**Decision:** Keep raw literary texts, processed datasets, and generated embeddings outside the public GitHub repository.

**Reason:** Dataset licensing and redistribution rights require further verification. Local storage also avoids uploading large generated files.

---

## Week 8 – Technical Decisions

**Date:** December 9, 2026

| Decision | Reason |
|---|---|
| Reject a fixed similarity threshold as the main validation method | Valid and invalid queries received overlapping similarity scores |
| Introduce vocabulary-based validation | Improved recognition of meaningful input |
| Preserve the rule-based validator | Allows comparison between validation versions |
| Use an unseen validation test set | Reduces dependence on development test cases |
| Extend evaluation to 15 queries | Provides a broader set of experimental results |
| Remove duplicate query-book assessment cases | Avoids repeated relevance assessment |
| Hide model names during relevance assessment | Reduces potential model-related bias |
| Preserve uncertain relevance labels | Avoids unsupported classification |
| Calculate minimum and maximum Precision@5 | Accounts for uncertain assessments |
| Preserve the current 123-book dataset | Maintains consistency with existing experiments and embeddings |
| Exclude original book texts from public distribution | Redistribution permissions remain unverified |

### Deferred Decisions

Language filtering will be considered after additional language verification.

Further relevance assessment is required before selecting an overall best-performing recommendation method.

Paraphrased recommendation relevance assessment has been postponed until the next development phase.

## Week 9 – Architecture Refactoring

Following professor feedback, the project was
reorganized into a layered modular architecture.

The main application, recommendation algorithms,
data access, validation, preparation scripts and
evaluation tools now have separate responsibilities.

Existing algorithms and datasets were preserved.

All four regression test groups passed after
the refactoring.