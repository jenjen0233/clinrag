# Clinrag

This clinrag is a clinical NLP system built on public MTSamples notes. It classifies notes by specialty, extracts medications, diagnoses, and procedures, and answers questions with citations that point back to the source note.

# Why

Clinical notes are messy, unstructured data. With the growing aging population, it would be more useful to have a rag agent that can search and return the information we need instantly with accuracy to reduce the workload of healthcare providers.

# Status

This is an early development: package structure, MTSamples loade, text cleaning, and tests. Planned: specialty classification, entity extraction, retrieval, cited Q&A, and evaluation.

## Quickstart

Requires [uv](https://docs.astral.sh/uv/) and Python 3.12+.

```bash
git clone https://github.com/jenjen0233/clinrag.git
cd clinrag
uv sync
uv run pytest
```

## Data and safety

- Uses MTSamples, a public dataset of de-identified sample medical
  transcriptions (available on Kaggle). The data is **not** committed to
  this repo.
- Contains no real patient data (PHI).
