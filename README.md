# LiteraMK-AI

## AI Book Discovery and Recommendation System

LiteraMK-AI is a content-based recommendation system
designed to help readers discover literary works
based on their interests, themes and emotions.

Developed for the Introduction to Artificial Intelligence
course at South East European University (SEEU).

## Recommendation Methods

| Method | Description |
|---|---|
| Ranked Keyword Baseline | Matches query keywords with book content. |
| TF-IDF + Cosine Similarity | Compares texts using word importance. |
| Semantic Embeddings | Compares learned representations of text meaning. |

The semantic recommender uses the pretrained
`intfloat/multilingual-e5-small` model.

No additional model training was performed.

## Dataset

| Parameter | Value |
|---|---:|
| Literary works | 123 |
| Total words | 5,869,232 |
| Maximum TF-IDF features | 10,000 |
| Text chunks | 48,941 |
| Chunk size | 150 words |
| Chunk overlap | 30 words |
| Embedding dimensions | 384 |
| Vocabulary entries | 210,055 |

The original texts, processed data and embeddings
are stored locally. Redistribution permissions
have not been verified.

## System Architecture

The project follows a layered modular architecture.

```mermaid
flowchart TD
    A[Streamlit User Interface] --> B[Recommendation Service]
    B --> C[Input Validation]
    B --> D[Recommendation Algorithms]
    D --> E[Data Access Layer]
    C --> E
    E --> F[Local Data Files]
    G[Central Configuration] -.-> E
    G -.-> D
```

The main application is separated from offline
processing, experimental evaluation and testing.

See [System Architecture](docs/architecture.md)
for the complete architectural description.

## Project Structure

```text
LiteraMK-AI/
├── app.py
├── src/
│   ├── config.py
│   ├── data_access.py
│   ├── recommenders/
│   ├── services/
│   └── validation/
├── scripts/
├── evaluation/
│   └── results/
├── tests/
├── data/
│   ├── raw/
│   └── processed/
├── docs/
├── requirements.txt
└── README.md
```

- `src/`: Core application logic.
- `scripts/`: Data preparation and inspection.
- `evaluation/`: Experiments and relevance assessment.
- `evaluation/results/`: Experimental CSV results.
- `tests/`: Automated regression tests.
- `docs/`: Technical documentation.

## Installation

Clone the repository:

```bash
git clone https://github.com/Viktorijaaaa/LiteraMK-AI.git
cd LiteraMK-AI
```

Create and activate the virtual environment
on Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Dataset Preparation

The original dataset must be obtained separately
with appropriate usage permissions.

Place the original dataset in `data/raw/`.

Run the following commands from the project root
when data preparation is required:

```bash
python -m scripts.prepare_data
python -m scripts.validate_data
python -m scripts.build_vocabulary
python -m scripts.prepare_chunks
python -m scripts.build_embeddings
```

Embedding generation is an offline operation.
Existing valid embeddings can be reused.

## Running the Application

```bash
python -m streamlit run app.py
```

Example query:

`љубов семејство традиција`

The application returns up to five literary
recommendations and displays their titles, authors,
genres and matching or similarity scores.

## Evaluation Tools

Human relevance evaluation:

```bash
python -m streamlit run evaluation/human_evaluation_app.py --server.port 8502
```

Paraphrased query evaluation:

```bash
python -m streamlit run evaluation/paraphrase_evaluation_app.py --server.port 8503
```

These tools require the prepared local dataset
and existing relevance review files.

## Previous Experimental Results

| Metric | Baseline | TF-IDF | Semantic |
|---|---:|---:|---:|
| Preliminary Precision@5 | 96% | 96% | 96% |
| Average Overlap@5 | 12% | 16% | 24% |
| Extended average response time | 0.105314 s | 0.041348 s | 0.065929 s |

The preliminary precision values are based on
AI-assisted relevance assessment.

Recommendation overlap measures consistency,
not relevance.

Extended evaluation generated 225 recommendations
across 15 queries and three methods.

For the query "осаменост и тага", the limited
human relevance assessment produced:

| Method | Precision@5 |
|---|---:|
| Ranked Keyword Baseline | 40–60% |
| TF-IDF | 80–100% |
| Semantic Embeddings | 80% |

These results do not establish overall model quality.

## Input Validation

The vocabulary-based validator achieved 96.67%
accuracy on the previous 30 unseen validation cases.

Uncommon valid words may still be rejected.

## Automated Testing

Run:

```bash
python -m unittest discover -s tests -v
```

After architecture refactoring, all four regression
test groups passed.

The checks cover:

- Dataset integrity
- Input validation
- Recommendation service
- Previously recorded recommendation rankings

## Week 9 Architecture Improvements

Following feedback from the professor, the project
was reorganized to improve maintainability.

The refactoring introduced:

- A centralized configuration module
- Shared data access functions
- Cached and lazy model initialization
- A separate recommendation service
- Organized scripts and evaluation modules
- Automated regression tests

Existing recommendation rankings were preserved
for the tested queries.

## Current Limitations

- Limited dataset and evaluation sample.
- Unverified language and redistribution rights.
- Limited vocabulary coverage.
- No calibrated semantic similarity threshold.
- Incomplete independent relevance assessment.
- No verified public deployment.

## Documentation

- [Architecture](docs/architecture.md)
- [Evaluation](docs/evaluation.md)
- [Data Card](docs/data_card.md)
- [Error Analysis](docs/error_analysis.md)
- [Decision Log](docs/decision_log.md)
- [Responsible AI](docs/responsible_ai.md)
- [AI Usage Log](docs/ai_usage_log.md)
- [Source List](docs/source_list.md)
- [Week 7 Progress](docs/week_7_progress.md)
- [Week 8 Progress](docs/week_8_progress.md)
- [Evidence](docs/evidence/)

## AI Assistance

ChatGPT was used for explanations, implementation
assistance, architecture refactoring, debugging,
evaluation design and documentation.

AI-assisted relevance labels require independent
human verification.

The application and regression tests were executed
locally by the student.

## Project Information

- University: South East European University
- Faculty: Contemporary Sciences and Technologies
- Course: Introduction to Artificial Intelligence
- Student: Viktorija Ilievska
- Academic Year: 2026/2027
- Project Type: Individual Project

## Week 9 Improvements

- Layered project architecture.
- Centralized configuration and data access.
- Separate recommendation and validation services.
- Optional confirmation for unknown words.
- Automatic dataset language identification.
- Paraphrased query relevance evaluation.
- Eight successfully passed automated tests.

Run the automated tests:

    python -m unittest discover -s tests -v

Full progress report: [Week 9](docs/week_9_progress.md)