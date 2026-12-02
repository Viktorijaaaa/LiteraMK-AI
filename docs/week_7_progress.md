# Week 7 – Project Progress Report

## Project Information

**Project:** LiteraMK-AI – AI Book Discovery and Recommendation System

**Course:** Introduction to Artificial Intelligence

**Teaching Week:** 7

**Project Week:** 5

## 1. Weekly Objectives

The main objective of this week was to improve the recommendation system by introducing semantic text understanding and comparing three different recommendation methods.

The additional objectives were to improve the user interface, evaluate system performance, test different types of user input, and identify the limitations of the implemented methods.

## 2. Implemented Recommendation Methods

Three recommendation methods are now implemented:

- **Ranked Keyword Baseline:** Ranks books according to the number of matching keywords.
- **TF-IDF and Cosine Similarity:** Recommends books based on word importance and textual similarity.
- **Semantic Embeddings:** Uses a pretrained multilingual language model to identify semantic and contextual similarities between user interests and book content.

The semantic model was introduced because keyword-based methods depend strongly on the words used in the query.

## 3. Semantic Model

The selected model is `intfloat/multilingual-e5-small`.

It converts text into numerical vectors containing 384 dimensions. These vectors represent learned textual features and allow the system to compare texts based on their semantic similarity.

The model is pretrained. No additional model training was performed during this project.

## 4. Text Chunking and Embedding Generation

Since complete books are too long for the model's input limit, the texts were divided into smaller overlapping sections.

| Parameter | Value |
|---|---:|
| Total literary works | 123 |
| Chunk size | 150 words |
| Chunk overlap | 30 words |
| Total chunks | 48,941 |
| Embedding dimensions | 384 |
| Model token limit | 512 |
| Embedding generation time | 88.65 minutes |

The generated embeddings were saved locally and are reused when the user submits a new query.

## 5. Semantic Recommendation Process

The user query is converted into an embedding and compared with the stored text embeddings using cosine similarity.

For each literary work, the three most similar text chunks are selected. Their average similarity score is used as the final book score.

The system ranks the literary works and returns the five highest-ranked recommendations.

## 6. Comparative Evaluation

Five test queries were used to compare the three recommendation methods.

A total of 75 recommendations were evaluated using Precision@5 and response time.

| Method | Relevant Recommendations | Average Precision@5 | Average Response Time |
|---|---:|---:|---:|
| Ranked Baseline | 24/25 | 96% | 0.103785 s |
| TF-IDF | 24/25 | 96% | 0.037098 s |
| Semantic Embeddings | 24/25 | 96% | 0.058774 s |

The relevance labels are preliminary and were assigned with AI assistance based on selected text excerpts.

TF-IDF achieved the fastest average response time. All three methods achieved the same preliminary Precision@5.

The measured response times exclude initial model loading.

## 7. Paraphrased Query Testing

Five additional queries were created by expressing the original interests using different words.

The purpose was to investigate how consistently each method recommends books when the wording changes.

| Method | Average Recommendation Overlap | Average Response Time |
|---|---:|---:|
| Ranked Baseline | 12% | 0.219688 s |
| TF-IDF | 16% | 0.036835 s |
| Semantic Embeddings | 24% | 0.055130 s |

The semantic model achieved the highest average recommendation overlap in this experiment.

However, recommendation overlap measures consistency, not relevance. The paraphrased recommendations have not yet been independently evaluated for relevance.

## 8. User Interface Improvements

The Streamlit application was updated to support all three recommendation methods.

The updated interface allows users to:

- Enter their interests in Macedonian.
- Select a recommendation method.
- View the five highest-ranked literary works.
- View similarity scores or keyword matching scores.
- View the number of recommendations and processing time.
- Receive warnings for empty or unsupported input.

## 9. Functional Testing

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Ranked Baseline | Display recommendations | Five recommendations | PASS |
| TF-IDF | Display ranked recommendations | Five recommendations | PASS |
| Semantic Embeddings | Display semantic recommendations | Five recommendations | PASS |
| Paraphrased Query | Process alternative wording | Five recommendations | PASS |
| Empty Input | Display warning | Warning displayed | PASS |
| Invalid Input | Display warning | Warning displayed | PASS |
| Meaningless Cyrillic Input | Reject meaningless input | Five recommendations returned | FAIL |

Six out of seven functional tests passed.

## 10. Challenges and Solutions

### Keyword Dependency

The original recommendation method depended on matching words.

A semantic embedding model was introduced to investigate contextual and semantic similarity.

### Long Literary Texts

Complete books exceeded the model's input limit.

Text chunking with overlapping sections was implemented.

### Installation Problems

A network timeout occurred during the installation of PyTorch.

The installation was completed successfully using an increased timeout and additional retries.

### Embedding Generation Time

Generating embeddings for 48,941 text chunks required significant processing time.

The embeddings were saved locally to avoid repeating this process for every query.

## 11. Current Limitations

- The dataset contains only 123 literary works.
- The dataset source and usage rights require further verification.
- Some literary works have non-Macedonian titles. Their language and relationship to the project scope require further investigation.
- The semantic model can return recommendations for meaningless Cyrillic input.
- The current input validation checks for Cyrillic characters rather than complete language validity.
- Similarity scores are not probabilities or accuracy percentages.
- The evaluation uses a small number of test queries.
- Relevance assessments are preliminary and AI-assisted.
- Different excerpt selection methods were used during relevance assessment.
- The system does not currently use individual reading histories or user profiles.

## 12. Responsible AI and Human Oversight

The system provides recommendations rather than final decisions.

Users can select the recommendation method and decide whether the suggested literary works match their interests.

The application explains that similarity scores do not represent accuracy percentages.

The current prototype does not require user accounts or personal reading histories.

## 13. Next Steps

- Improve validation for meaningless queries.
- Investigate an appropriate similarity threshold using additional test data.
- Verify the language and licensing information of the dataset.
- Expand the evaluation dataset.
- Conduct independent human relevance assessment.
- Evaluate the relevance of paraphrased query recommendations.
- Improve the presentation of recommendation explanations.

## 14. Current Project Status

The project now has a functional prototype with three recommendation methods, a working Streamlit interface, comparative evaluation results, and documented functional testing.

The current results demonstrate the feasibility of the proposed approach, while further evaluation is required to establish its general effectiveness.

## 15. AI Assistance Disclosure

ChatGPT was used to assist with algorithm explanations, code development, debugging, documentation, test design, and preliminary relevance assessment.

The code was executed and tested locally by the student. AI-assisted relevance assessments require further human verification.