# Transformer-Based HR Candidate Screening

A lightweight HR candidate screening and ranking system developed as a graduation thesis project.

The system uses Hugging Face Sentence Transformers together with rule-based scoring to evaluate and rank synthetic candidate profiles for a Data Engineer position.

## Features

- Synthetic candidate profile generation
- Candidate information extraction
- Sentence Transformer-based semantic similarity
- Rule-based scoring for skills, experience, location, and age
- Candidate ranking and shortlisting
- SQLite database integration
- Simple Flask web interface

## Technologies

- Python
- Hugging Face Sentence Transformers
- Flask
- SQLite
- Pandas
- NumPy
- HTML and CSS

## Project Structure

```text
├── data/
│   └── synthetic_profiles.csv
├── src/
│   ├── templates/
│   ├── app.py
│   ├── database.py
│   ├── extractor.py
│   ├── profile_generator.py
│   ├── scorer.py
│   └── similarity_engine.py
├── requirements.txt
└── README.md

## Pull Request Practice

This line was added on a separate branch to demonstrate the pull request workflow.