# System Architecture – LiteraMK-AI

## 1. Architecture Overview

LiteraMK-AI is a content-based recommendation system
for discovering literary works based on user interests.

The project uses a layered modular architecture.
All components run locally as part of one application.

Each layer has a separate responsibility.

## 2. Architecture Diagram

```mermaid
flowchart TD
    U[User] --> UI[Presentation Layer - Streamlit]
    UI --> S[Recommendation Service]
    S --> V[Input Validation]
    S --> R[Recommendation Layer]
    R --> B[Keyword Baseline]
    R --> T[TF-IDF]
    R --> E[Semantic Embeddings]
    B --> D[Data Access Layer]
    T --> D
    E --> D
    V --> D
    D --> F[Local Data Files]
    C[Central Configuration] -.-> D
    C -.-> R
    P[Offline Scripts] --> F
    EV[Evaluation Tools] --> R
    EV --> ER[Evaluation Results]
```

## 3. Architecture Layers

| Layer | Responsibility |
|---|---|
| Presentation | User input and result display |
| Service | Validation, method selection and response time |
| Recommendation | Recommendation algorithms |
| Data Access | Loading and caching data |
| Configuration | Central paths and model parameters |

The evaluation tools and offline preparation scripts
are separated from the main application.

## 4. Project Structure

```text
LiteraMK-AI/
├── app.py
├── src/
│   ├── config.py
│   ├── data_access.py
│   ├── recommenders/
│   │   ├── baseline.py
│   │   ├── tfidf.py
│   │   └── semantic.py
│   ├── services/
│   │   └── recommendation_service.py
│   └── validation/
│       └── query_validator.py
├── scripts/
├── evaluation/
│   └── results/
├── tests/
├── data/
├── docs/
├── README.md
└── requirements.txt
```

## 5. Data Access and Configuration

The configuration module defines dataset paths,
model parameters and recommendation settings.

The data access module loads:

- 123 literary works
- 48,941 text chunks
- 384-dimensional embeddings
- 210,055 vocabulary entries

Data is cached to avoid unnecessary repeated loading.

The embedding matrix dimensions are checked against
the number of text chunks before semantic retrieval.

The existing dataset and embeddings are unchanged.

## 6. Recommendation Algorithms

### Ranked Keyword Baseline

The baseline counts unique query keywords that occur
in each literary work.

The books are ranked by their matching scores.

Implementation: `src/recommenders/baseline.py`

### TF-IDF and Cosine Similarity

TF-IDF represents books and user queries as numerical
vectors using up to 10,000 features.

TF-IDF(t,d) = TF(t,d) * IDF(t)

Cosine similarity compares the query vector
with each book vector.

cosine(q,d) = (q dot d) / (||q|| * ||d||)

The model is initialized when needed and cached.

Implementation: `src/recommenders/tfidf.py`

### Semantic Embeddings

The semantic recommender uses the pretrained
intfloat/multilingual-e5-small model.

Books are divided into overlapping chunks.

- Chunk size: 150 words
- Chunk overlap: 30 words
- Embedding dimensions: 384
- Model token limit: 512

The query embedding is compared with stored chunk
embeddings using cosine similarity.

The final book score is the mean similarity of
up to three highest-scoring chunks.

The five highest-ranked books are returned.

Implementation: `src/recommenders/semantic.py`

## 7. Service Layer

The recommendation service:

1. Normalizes user input.
2. Validates the query.
3. Selects the recommendation method.
4. Prepares the required resources.
5. Generates recommendations.
6. Measures recommendation response time.
7. Returns the results to the user interface.

Response time excludes initial model loading.

Implementation:
`src/services/recommendation_service.py`

## 8. Input Validation

The validator checks:

- Empty input
- Allowed Macedonian characters
- Repeated letters
- Vocabulary coverage

At least 60% of extracted words must appear
in the generated vocabulary.

The validator can still reject uncommon valid words
or accept meaningless combinations of known words.

Implementation: `src/validation/query_validator.py`

## 9. Offline Processing

```mermaid
flowchart LR
    A[Original Dataset] --> B[Preprocessing]
    B --> C[Processed Books]
    C --> D[Vocabulary]
    C --> E[Text Chunking]
    E --> F[E5 Model]
    F --> G[Stored Embeddings]
```

Offline scripts are stored in `scripts/`.

Embedding generation is separate from online
recommendation requests.

## 10. Evaluation and Testing

Evaluation scripts are stored in `evaluation/`.

CSV results are stored in `evaluation/results/`.

Human relevance assessment tools operate separately
from the main application.

Timed experiments prepare models before measuring
recommendation response time.

Regression tests are stored in `tests/`.

Run regression tests with:

python -m unittest discover -s tests -v

All four regression test groups passed after
the architecture refactoring.

The regression checks confirmed dataset integrity,
input validation, service functionality and identical
ranked recommendations for previously tested queries.

## 11. Week 9 Refactoring

The project structure was reorganized following
feedback received during the previous presentation.

Main improvements:

- Clear separation of responsibilities
- Centralized configuration
- Reusable data access functions
- Lazy model initialization and caching
- Separate recommendation service
- Separation of experimental scripts from runtime code
- Automated regression testing

The recommendation algorithms and existing
experimental results were preserved.

## 12. Limitations

- Similarity scores are not accuracy percentages.
- Vocabulary-based validation has limited coverage.
- Exact dataset languages remain unverified.
- Dataset redistribution permissions remain unverified.
- Human relevance evaluation is still limited.
- Independent assessment is still needed.
- Matching embedding dimensions do not independently
  guarantee correct chunk ordering.

Original literary texts are not distributed through
the public repository without verified permission.