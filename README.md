# Telugu WordPiece Tokenizer using Hugging Face Tokenizers

## Overview

This project demonstrates how to build a custom **WordPiece Tokenizer** for the **Telugu language** using the Hugging Face `tokenizers` library. The tokenizer is trained on a Telugu text corpus extracted from news data and can tokenize, encode, and decode Telugu text efficiently.

The project performs preprocessing, tokenizer training, vocabulary generation, and text tokenization using the WordPiece algorithm.

---

## Features

- Train a custom Telugu WordPiece tokenizer
- Read Telugu dataset from CSV
- Combine heading and body text for training
- Generate custom tokenizer vocabulary
- Encode Telugu text into tokens
- Generate Token IDs
- Decode Token IDs back into readable Telugu text
- Save and reload the trained tokenizer

---

## Technologies Used

- Python
- Hugging Face Tokenizers
- Pandas

---

## Project Structure

```
Tokenization/
│
├── telugu_tokenizer/
│   └── telugu_wordpiece_tokenizer.json
│
├── updatedtest_dataset.csv
├── telugu_corpus.txt
├── H1.py
└── README.md
```

---

## Dataset

The dataset contains Telugu news articles.

Required columns:

- heading
- body

The program combines both columns into a single sentence before training the tokenizer.

Example:

```
Heading:
నా పేరు రాజు

Body:
నేను హైదరాబాద్ నుండి వచ్చాను
```

Combined text:

```
నా పేరు రాజు నేను హైదరాబాద్ నుండి వచ్చాను
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/ManiShankar970/Tokenization.git
```

Move into the project folder

```bash
cd Tokenization
```

Install dependencies

```bash
pip install tokenizers pandas
```

---

## How It Works

### Step 1

Load the Telugu dataset.

### Step 2

Initialize the WordPiece tokenizer.

### Step 3

Configure

- Lowercase normalization
- Accent stripping
- Whitespace pre-tokenizer

### Step 4

Train the tokenizer using the Telugu corpus.

Training parameters:

- Vocabulary Size: 100000
- Minimum Frequency: 2
- Special Tokens:
  - `[PAD]`
  - `[UNK]`
  - `[CLS]`
  - `[SEP]`
  - `[MASK]`

### Step 5

Save the trained tokenizer.

### Step 6

Reload the tokenizer.

### Step 7

Encode Telugu text into WordPiece tokens.

### Step 8

Decode token IDs back into Telugu text.

---

## Example Output

Input Text

```
నా పేరు రాజు. నేను హైదరాబాద్ నుండి వచ్చాను.
```

Example Output

```
Tokens:
['నా', 'పేరు', 'రాజు', '.', 'నేను', 'హైదరాబాద్', 'నుండి', 'వచ్చాను', '.']

Token IDs:
[145, 286, 912, 18, 211, 682, 354, 490, 18]

Decoded Text:
నా పేరు రాజు. నేను హైదరాబాద్ నుండి వచ్చాను.
```

*Note: Token IDs may vary depending on the trained vocabulary.*

---

## Training Configuration

| Parameter | Value |
|----------|-------|
| Model | WordPiece |
| Vocabulary Size | 100000 |
| Min Frequency | 2 |
| Pre-tokenizer | Whitespace |
| Decoder | WordPiece |
| Language | Telugu |

---

## Applications

This tokenizer can be used in:

- Natural Language Processing (NLP)
- Telugu Language Processing
- Machine Translation
- Text Classification
- Sentiment Analysis
- Named Entity Recognition
- Language Modeling
- Question Answering Systems
- AI/ML Research

---

## Future Improvements

- Train on larger Telugu datasets
- Support multilingual tokenization
- Integrate with Transformer models
- Deploy tokenizer as an API
- Optimize vocabulary for better performance

---


## License

This project is developed for educational and research purposes.
