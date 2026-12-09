
# LiteraMK-AI

## AI Book Discovery and Recommendation System

LiteraMK-AI is a content-based recommendation system
designed to help readers discover Macedonian literary
works based on their interests, moods, and themes.

The project was developed for the Introduction to
Artificial Intelligence course at South East European
University (SEEU).

## Project Objectives

- Help readers discover Macedonian literature.
- Recommend literary works based on user interests.
- Compare different recommendation algorithms.
- Investigate semantic similarities between texts.
- Provide a simple and interactive user interface.
- Evaluate recommendation quality and performance.

## Recommendation Methods

### 1. Ranked Keyword Baseline

Ranks literary works according to the number of
matching query keywords.

This method provides a simple reference for
comparative evaluation.

### 2. TF-IDF and Cosine Similarity

Transforms literary texts into numerical vectors
based on word importance.

Cosine similarity is used to compare the user query
with the literary works.

### 3. Semantic Embeddings

Uses the pretrained multilingual model
`intfloat/multilingual-e5-small`.

The model converts text into 384-dimensional vectors
and compares learned textual representations.

Literary texts are divided into overlapping chunks.
The final book score is calculated using the average
similarity of the three highest-scoring chunks.

No additional model training was performed.

## Dataset

| Parameter | Value |
|---|---:|
| Literary works | 123 |
| Total words | 5,869,232 |
| TF-IDF features | 10,000 |
| Text chunks | 48,941 |
| Chunk size | 150 words |
| Chunk overlap | 30 words |
| Embedding dimensions | 384 |
| Model token limit | 512 |
| Embedding generation time | 88.65 minutes |

The dataset contains literary texts and metadata,
including titles, authors, genres, and publication years.

Raw literary texts, processed datasets, and generated
embeddings are not included in the public repository
because their redistribution rights require verification.

## System Architecture

```mermaid
flowchart TD
    A[Literary Dataset] --> B[Data Preprocessing]
    B --> C[Processed Books]

    C --> D[Keyword Baseline]
    C --> E[TF-IDF]
    C --> F[Text Chunking]
    F --> G[Multilingual E5 Model]
    G --> H[Stored Embeddings]

    I[User Query] --> J[Input Validation]
    J --> K[Method Selection]

    K --> D
    K --> E
    K --> L[Semantic Recommender]

    H --> L

    D --> M[Ranked Recommendations]
    E --> M
    L --> M

    M --> N[Streamlit Interface]
```

## Technologies

- Python
- Pandas
- NumPy
- Scikit-learn
- Sentence Transformers
- PyTorch
- Streamlit
- Git and GitHub
- Visual Studio Code

## User Interface

The Streamlit application allows users to:

- Enter interests in Macedonian.
- Select a recommendation method.
- View up to five recommended literary works.
- View titles, authors, and genres.
- View matching and similarity scores.
- View processing time.
- Receive input validation warnings.

Example query:

`љубов семејство традиција`

Example paraphrased query:

`независност и припадност кон родната земја`

## Experimental Results

### Comparative Evaluation

| Metric | Baseline | TF-IDF | Semantic |
|---|---:|---:|---:|
| Relevant recommendations | 24/25 | 24/25 | 24/25 |
| Preliminary Precision@5 | 96% | 96% | 96% |
| Average response time | 0.103785 s | 0.037098 s | 0.058774 s |
| Paraphrased response time | 0.219688 s | 0.036835 s | 0.055130 s |
| Average Overlap@5 | 12% | 16% | 24% |

TF-IDF achieved the fastest average response time.

Semantic Embeddings achieved the highest average
recommendation overlap in the paraphrased query
experiment.

Relevance labels are preliminary and were assigned
with AI assistance based on selected text excerpts.

Recommendation overlap measures consistency,
not recommendation relevance.

Response times exclude initial model loading and
offline embedding generation.

### Functional Testing

| Test | Status |
|---|---|
| Ranked Keyword Baseline | PASS |
| TF-IDF | PASS |
| Semantic Embeddings | PASS |
| Paraphrased Query | PASS |
| Empty Input | PASS |
| Invalid Input | PASS |
| Meaningless Cyrillic Input | FAIL |

Total tests: 7

Passed tests: 6

Failed tests: 1

Functional test pass rate: 85.71%

## Project Structure

```text
LiteraMK-AI/
├── data/
│   ├── raw/
│   └── processed/
├── docs/
│   ├── evidence/
│   ├── architecture.md
│   ├── data_card.md
│   ├── decision_log.md
│   ├── error_analysis.md
│   ├── evaluation.md
│   ├── responsible_ai.md
│   ├── ai_usage_log.md
│   ├── source_list.md
│   └── week_7_progress.md
├── src/
│   ├── prepare_data.py
│   ├── validate_data.py
│   ├── baseline.py
│   ├── baseline_ranked.py
│   ├── recommender.py
│   ├── test_semantic.py
│   ├── prepare_chunks.py
│   ├── benchmark_embeddings.py
│   ├── build_embeddings.py
│   ├── semantic_recommender.py
│   ├── compare_all_models.py
│   ├── review_semantic.py
│   ├── calculate_all_metrics.py
│   ├── test_paraphrased_queries.py
│   └── calculate_paraphrased_metrics.py
├── tests/
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

The structure shows the main project files.
Additional development and evaluation scripts
are available in the source directory.

## Installation

Clone the repository:

```bash
git clone https://github.com/Viktorijaaaa/LiteraMK-AI.git
cd LiteraMK-AI
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

## Dataset Preparation

The original dataset must be obtained separately
with appropriate usage permissions.

Place the original dataset in `data/raw/`.

Prepare and validate the dataset:

```bash
python src/prepare_data.py
python src/validate_data.py
```

Generate text chunks:

```bash
python src/prepare_chunks.py
```

Generate semantic embeddings:

```bash
python src/build_embeddings.py
```

Embedding generation is an offline operation and
may require significant processing time.

It does not need to be repeated for every query.

## Running the Application

After preparing the required local dataset and
embeddings, run:

```bash
python -m streamlit run app.py
```

The application opens in the local web browser.

## Documentation

- [System Architecture](docs/architecture.md)
- [Evaluation](docs/evaluation.md)
- [Error Analysis](docs/error_analysis.md)
- [Data Card](docs/data_card.md)
- [Decision Log](docs/decision_log.md)
- [Responsible AI](docs/responsible_ai.md)
- [AI Usage Log](docs/ai_usage_log.md)
- [Source List](docs/source_list.md)
- [Week 7 Progress Report](docs/week_7_progress.md)
- [Project Evidence](docs/evidence/)

## Current Limitations

- Limited dataset size.
- Unverified dataset licensing and language information.
- No individual user profiles.
- Limited meaningful input validation.
- No calibrated semantic similarity threshold.
- Preliminary AI-assisted relevance assessment.
- Small evaluation query set.
- Similarity scores are not accuracy percentages.
- No verified public deployment.

## Future Improvements

- Improve query validation.
- Investigate semantic similarity thresholds.
- Expand the literary dataset.
- Verify dataset licensing and language information.
- Conduct independent human relevance assessment.
- Evaluate paraphrased recommendation relevance.
- Improve recommendation explanations.

## AI Assistance

ChatGPT was used to assist with algorithm explanations,
implementation, debugging, evaluation design,
preliminary relevance assessment, and documentation.

The code was executed and tested locally by the student.

AI-assisted evaluation results require further
independent human verification.

## Project Information

University: South East European University (SEEU)

Faculty: Contemporary Sciences and Technologies

Course: Introduction to Artificial Intelligence

Student: Viktorija Ilievska

Academic Year: 2026/2027

Project Type: Individual Project

## Project Status

Functional prototype with three recommendation
methods, an interactive user interface, comparative
evaluation, and documented limitations.

The project is under active development.

---

## Week 8 – Latest Improvements

### Improved Input Validation

The application now uses vocabulary-based input validation to identify meaningless queries and improve the handling of valid Macedonian words.

| Validation Method | Development Accuracy | Unseen Accuracy |
|---|---:|---:|
| Rule-Based V1 | 86.67% | 73.33% |
| Vocabulary-Based V2 | 100% | 96.67% |

Each test set contains 30 cases.

### Extended Evaluation

- 15 search queries
- 3 recommendation methods
- 225 generated recommendations
- 212 unique query-book assessment cases

### Average Response Time

| Method | Response Time |
|---|---:|
| Ranked Keyword Baseline | 0.105314 s |
| TF-IDF | 0.041348 s |
| Semantic Embeddings | 0.065929 s |

Response times exclude model initialization.

### Relevance Evaluation

For the query "осаменост и тага":

| Method | Precision@5 |
|---|---:|
| Ranked Keyword Baseline | 40–60% |
| TF-IDF | 80–100% |
| Semantic Embeddings | 80% |

These results are based on AI-assisted relevance assessment for one query. They do not represent overall performance across all 15 queries.

### Evaluation Tools

Run the main application:

```bash
python -m streamlit run app.py
```

Run the human relevance evaluation interface:

```bash
python -m streamlit run human_evaluation_app.py --server.port 8502
```

Run the paraphrased query evaluation interface:

```bash
python -m streamlit run paraphrase_evaluation_app.py --server.port 8503
```

These applications require the locally prepared dataset and relevant project files.

### Dataset Analysis

The current dataset contains 123 books:

- 98 predominantly Cyrillic-script books.
- 25 predominantly Latin-script books.

Script analysis is not definitive language identification.

### Current Limitations

- Uncommon valid words may be rejected by the input validator.
- Extended relevance evaluation is incomplete.
- Paraphrased recommendation relevance assessment remains pending.
- Human relevance assessments are subjective and AI-assisted.
- Exact dataset languages and redistribution permissions remain unverified.

### Weekly Documentation

Detailed experimental results and development progress are available in:

[Week 8 Progress Report](docs/week_8_progress.md)