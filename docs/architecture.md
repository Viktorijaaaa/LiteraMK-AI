
# System Architecture – LiteraMK-AI

## 1. Architecture Overview

LiteraMK-AI is a content-based recommendation system
for discovering Macedonian literary works based on
user interests.

The system uses a modular architecture in which data
preprocessing, recommendation algorithms, evaluation,
and the user interface are separated.

The system consists of five main components:

- Data Collection and Preprocessing
- Text Representation
- Recommendation Engine
- Evaluation Module
- Streamlit User Interface

## 2. Overall System Architecture

```mermaid
flowchart TD
    A[Raw Literary Dataset] --> B[Data Preprocessing]
    B --> C[Processed Books Dataset]

    C --> D[Ranked Keyword Baseline]
    C --> E[TF-IDF Vectorization]
    C --> F[Text Chunking]

    F --> G[Multilingual E5 Model]
    G --> H[Stored Book Embeddings]

    I[User Input] --> J[Input Validation]
    J --> K[Method Selection]

    K --> D
    K --> E
    K --> L[Semantic Recommender]

    H --> L

    D --> M[Ranked Recommendations]
    E --> M
    L --> M

    M --> N[Top 5 Literary Works]
    N --> O[Streamlit Interface]
```

## 3. Data Layer

The original dataset contains literary texts and
metadata about literary works.

The preprocessing module combines the available
metadata with the corresponding literary texts.

The processed dataset contains 123 literary works.

Main dataset fields:

| Field | Description |
|---|---|
| code | Literary work identifier |
| title | Title of the literary work |
| author | Author name |
| genre | Literary genre |
| year | Publication year |
| text | Processed literary text |
| word_count | Number of words |
| source_files | Original source files |

The processed dataset is stored locally in:

`data/processed/books.csv`

## 4. Ranked Keyword Baseline

The baseline provides a simple reference method
for evaluating the AI recommendation methods.

The system separates the query into unique keywords
and checks whether each keyword appears in the
literary text.

Each matching keyword increases the book score by one.

The books are ranked according to their matching scores.

```mermaid
flowchart TD
    A[User Query] --> B[Extract Unique Keywords]
    B --> C[Search Literary Texts]
    C --> D[Count Matching Keywords]
    D --> E[Rank Books]
    E --> F[Top 5 Recommendations]
```

Implementation:

`src/baseline_ranked.py`

## 5. TF-IDF Recommendation Architecture

TF-IDF converts literary texts into numerical vectors
based on word frequency and word importance.

The current TF-IDF matrix contains:

- 123 literary works
- 10,000 features

Matrix shape:

`123 x 10000`

The user query is transformed using the same
TF-IDF vectorizer.

Cosine similarity is used to compare the query vector
with the book vectors.

```mermaid
flowchart TD
    A[Processed Books] --> B[TF-IDF Vectorizer]
    B --> C[Book TF-IDF Matrix]

    D[User Query] --> E[Query TF-IDF Vector]

    C --> F[Cosine Similarity]
    E --> F

    F --> G[Filter Positive Scores]
    G --> H[Rank Books]
    H --> I[Top 5 Recommendations]
```

Implementation:

`src/recommender.py`

## 6. Semantic Embedding Architecture

The semantic recommendation method uses the
pretrained multilingual language model:

`intfloat/multilingual-e5-small`

The model converts text into 384-dimensional
numerical vectors.

The model is used without additional training
or fine-tuning.

### 6.1 Offline Processing

Complete literary works are divided into smaller
overlapping text chunks.

| Parameter | Value |
|---|---:|
| Literary works | 123 |
| Chunk size | 150 words |
| Chunk overlap | 30 words |
| Total chunks | 48,941 |
| Embedding dimensions | 384 |
| Model token limit | 512 |
| Embedding generation time | 88.65 minutes |

```mermaid
flowchart TD
    A[Processed Books] --> B[Text Chunking]
    B --> C[48941 Text Chunks]
    C --> D[Multilingual E5 Model]
    D --> E[384-Dimensional Embeddings]
    E --> F[Local Embedding Storage]
```

Generated embedding matrix:

`48941 x 384`

The embeddings are stored locally in:

`data/processed/book_embeddings.npy`

The corresponding text chunks are stored in:

`data/processed/book_chunks.csv`

Implementation:

- `src/prepare_chunks.py`
- `src/benchmark_embeddings.py`
- `src/build_embeddings.py`

### 6.2 Online Recommendation Process

When the user submits a query, the pretrained model
generates a normalized query embedding.

The query embedding is compared with the stored
chunk embeddings.

Because the embeddings are normalized, their dot
product is equivalent to cosine similarity.

For each literary work, the three highest-scoring
chunks are selected.

Their average similarity is used as the final
book score.

The five highest-ranked literary works are returned.

```mermaid
flowchart TD
    A[User Query] --> B[Multilingual E5 Model]
    B --> C[Query Embedding]

    D[Stored Chunk Embeddings] --> E[Cosine Similarity]
    C --> E

    E --> F[Group Chunks by Book]
    F --> G[Select Top 3 Chunks]
    G --> H[Calculate Average Similarity]
    H --> I[Rank Literary Works]
    I --> J[Top 5 Recommendations]
```

Implementation:

`src/semantic_recommender.py`

## 7. Mathematical Models

### 7.1 Keyword Matching Score

The baseline score is calculated as the number
of unique query keywords found in a literary work.

Each matching keyword contributes one point.

### 7.2 TF-IDF

TF-IDF combines term frequency and inverse
document frequency.

A simplified representation is:

TF-IDF(t,d) = TF(t,d) * IDF(t)

The implementation uses the scikit-learn
TfidfVectorizer with a maximum of 10,000 features.

### 7.3 Cosine Similarity

Cosine similarity measures the similarity between
two numerical vectors.

cosine(q,d) = (q dot d) / (||q|| * ||d||)

Where:

- q is the query vector.
- d is the document or chunk vector.
- ||q|| and ||d|| are the vector magnitudes.

### 7.4 Semantic Book Score

The final semantic book score is calculated as
the average similarity of its three highest-scoring
text chunks.

Book Score = (s1 + s2 + s3) / 3

Where s1, s2, and s3 are the three highest
chunk similarity scores.

This aggregation method is a design choice
that requires further experimental evaluation.

## 8. User Interface Layer

The application uses Streamlit to provide an
interactive user interface.

The interface allows users to:

- Enter interests in Macedonian.
- Select one of three recommendation methods.
- Generate literary recommendations.
- View titles, authors, and genres.
- View matching or similarity scores.
- View recommendation count and response time.
- Receive input validation warnings.

Implementation:

`app.py`

## 9. Input Validation

The application checks whether the query is empty
or contains Cyrillic characters.

```mermaid
flowchart TD
    A[User Input] --> B{Empty Input?}

    B -->|Yes| C[Display Warning]
    B -->|No| D{Contains Cyrillic?}

    D -->|No| E[Display Language Warning]
    D -->|Yes| F[Selected Recommendation Method]

    F --> G[Display Results]
```

The current validation does not determine whether
the Cyrillic input is meaningful.

This limitation was identified during functional
testing and requires further improvement.

## 10. Evaluation Architecture

The evaluation module compares the three
recommendation methods using the same test queries.

```mermaid
flowchart TD
    A[Test Queries] --> B[Ranked Baseline]
    A --> C[TF-IDF]
    A --> D[Semantic Embeddings]

    B --> E[Collect Recommendations]
    C --> E
    D --> E

    E --> F[Preliminary Relevance Assessment]
    E --> G[Response Time]
    E --> H[Recommendation Overlap]

    F --> I[Precision at 5]
    G --> J[Evaluation Results]
    H --> J
    I --> J
```

Evaluation scripts:

- `src/compare_all_models.py`
- `src/review_semantic.py`
- `src/calculate_all_metrics.py`
- `src/test_paraphrased_queries.py`
- `src/calculate_paraphrased_metrics.py`

Evaluation results are stored in the `tests` directory.

## 11. Technologies

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Dataset processing |
| NumPy | Numerical vector operations |
| Scikit-learn | TF-IDF and cosine similarity |
| Sentence Transformers | Semantic text embeddings |
| PyTorch | Pretrained model execution |
| Streamlit | Interactive user interface |
| Git | Version control |
| GitHub | Source code repository |
| VS Code | Development environment |

## 12. Architecture Design Decisions

The modular architecture separates the
recommendation algorithms from the user interface.

Offline embedding generation reduces the amount
of processing required during user interaction.

The three recommendation methods are maintained
separately to support comparative evaluation.

The current prototype operates locally and does
not require a separate database server or user
authentication system.

The raw dataset and generated embeddings are
stored locally and excluded from the public
repository because dataset usage rights require
further verification.

## 13. Current Architecture Limitations

- Limited input validation.
- No calibrated semantic similarity threshold.
- No individual user profiles.
- Limited dataset size.
- Unverified language and licensing information.
- No independent human relevance evaluation.
- No verified public deployment.

## 14. Conclusion

LiteraMK-AI uses a modular architecture that
integrates keyword matching, TF-IDF, semantic
embeddings, evaluation, and an interactive
user interface.

The architecture supports comparison between
different recommendation approaches and allows
future improvements without redesigning the
entire system.

---

## Week 8 – Architecture Improvements

The system architecture was extended with vocabulary-based input validation and separate evaluation tools.

### Updated Application Workflow

1. The user enters a search query.
2. The application normalizes the input.
3. The input validator checks the query using validation rules and vocabulary information.
4. Invalid input produces a warning message.
5. Valid input is passed to the selected recommendation method.
6. The recommendation method ranks the books.
7. The application displays the top five recommendations when available.

### New Components

| Component | Responsibility |
|---|---|
| build_vocabulary.py | Extracts vocabulary from the book dataset |
| input_validator.py | Validates user input |
| extended_evaluation.py | Evaluates three recommendation methods across 15 queries |
| human_evaluation_app.py | Supports structured book relevance assessment |
| paraphrase_evaluation_app.py | Supports paraphrased query relevance assessment |
| calculate_human_precision.py | Calculates minimum and maximum Precision@5 |
| check_dataset_language.py | Analyzes the writing scripts of book texts |

### Evaluation Architecture

The evaluation tools operate separately from the main recommendation application.

Recommendation results are stored in CSV files. Human assessments and written explanations are collected through separate Streamlit interfaces.

The evaluation results are then used to calculate performance metrics without modifying the original recommendation results.
