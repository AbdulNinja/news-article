# News Article Analysis

## Description

A Python program that analyzes a news article stored in a text file. It performs five types of text analysis:

1. Counts occurrences of a specific word.
2. Identifies the most frequently used word.
3. Calculates the average word length.
4. Counts the number of paragraphs.
5. Counts the number of sentences.

## Technologies Used

- Python 3
- Regular Expressions (`re`)
- Collections (`Counter`)
- Pytest

## Project Structure

```text
news-analysis/
├── main.py
├── news_article.txt
├── test_main.py
├── README.md
└── .gitignore
```

## Setup and Installation

Clone the repository and navigate into the project directory.

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

Install pytest:

```bash
python -m pip install pytest
```

## Running the Program

```bash
python main.py
```

## Running Tests

```bash
python -m pytest -v
```

## Edge Cases

The program handles empty input appropriately:

- Word not found returns `0`.
- Empty text for most common word returns `None`.
- Empty text for average word length returns `0`.
- Empty text for paragraph count returns `1`.
- Empty text for sentence count returns `1`.
