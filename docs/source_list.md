# LiteraMK-AI – Source List

## 1. Dataset Sources

The project uses a collection of Macedonian literary works consisting of:

- 128 literary text files in TXT format.
- An Excel metadata file named `Naslovi_knigi_tabela .xls`, containing 134 records.

Following preprocessing and validation, 123 literary works were included in the final dataset.

The exact original dataset source and its licensing conditions require further verification.

The original and processed literary texts are excluded from the public GitHub repository until redistribution rights are confirmed.

## 2. Technical References

### Python

Official Python documentation.

Used for programming, file processing, regular expressions, and execution time measurement.

https://docs.python.org/3/

### Pandas

Official Pandas documentation.

Used for reading Excel and CSV files, data preprocessing, dataset validation, and evaluation.

https://pandas.pydata.org/docs/

### Scikit-learn

Official Scikit-learn documentation.

Used for text vectorization and similarity calculations.

https://scikit-learn.org/stable/

### TF-IDF Vectorizer

Technical reference for transforming textual documents into TF-IDF feature vectors.

https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html

### Cosine Similarity

Technical reference for calculating similarity between numerical vectors.

https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html

### Streamlit

Official Streamlit documentation.

Used as a technical reference for the interactive recommendation interface.

https://docs.streamlit.io/

### XLRD

Technical reference for reading Excel files in XLS format.

https://xlrd.readthedocs.io/

## 3. Course Materials

South East European University (SEEU).

Course: Introduction to Artificial Intelligence.

Project reporting templates:

- Project Week 1 – Project Definition.
- Project Week 2 – Data and Baseline.
- Project Week 3 – Functional Workflow.
- Project Week 4 – Results and Evaluation.

These materials provide guidance regarding project structure, implementation, evaluation, documentation, and responsible AI.

## 4. Artificial Intelligence Assistance

OpenAI ChatGPT.

https://chatgpt.com/

ChatGPT provided substantial assistance with:

- Project planning.
- Technical explanations.
- Code generation and debugging.
- Evaluation methodology.
- Relevance assessment.
- Documentation drafting.

Detailed information is available in `docs/ai_usage_log.md`.

## 5. Source Verification and Attribution

The listed technical documentation provides references for the technologies implemented in the project. It does not imply that every reference was independently consulted during development.

Project-specific results were obtained through local execution of Python scripts and testing of the Streamlit application.

Dataset ownership, original publication sources, and redistribution permissions require further verification.

AI-assisted evaluation results require independent human review.

## Week 9 – Dataset Source Investigation

A matching archive filename was identified on the
Macedonian language digital resources website of MANU.

https://drmj.manu.edu.mk/

Archive:
https://drmj.manu.edu.mk/wp-content/uploads/2018/01/135-toma-makedonska-knizevnost.zip

Exact archive identity and redistribution permissions
remain unverified.

Original book texts remain excluded from GitHub.

### Language Identification

py3langid, version 0.4.0

https://github.com/lorien/py3langid

Used for local automated language identification
of literary texts.