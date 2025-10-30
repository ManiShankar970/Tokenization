# Step 1: Install the required libraries
# Run this command in your terminal or notebook:
# !pip install tokenizers pandas

from tokenizers import Tokenizer, models, trainers, pre_tokenizers, decoders
from tokenizers.normalizers import Lowercase, Sequence, StripAccents
import pandas as pd
import os
import sys
import io

# Step 2: Set up UTF-8 encoding for stdout (to handle Telugu characters)
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Step 3: Initialize a WordPiece model
tokenizer = Tokenizer(models.WordPiece(unk_token="[UNK]"))

# Step 4: Add a normalizer (optional, for preprocessing text)
tokenizer.normalizer = Sequence([Lowercase(), StripAccents()])  # Normalize text (e.g., lowercase, remove accents)

# Step 5: Add a pre-tokenizer (to split text into words)
tokenizer.pre_tokenizer = pre_tokenizers.Whitespace()

# Step 6: Add a decoder (to convert tokens back to text)
tokenizer.decoder = decoders.WordPiece()

# Step 7: Load the Telugu dataset from a CSV file
# Replace 'telugu_dataset.csv' with the path to your CSV file
csv_file_path = "updatedtest_dataset.csv"  # Path to your CSV file
df = pd.read_csv(csv_file_path)

# Assuming the CSV file has two columns: 'heading' and 'body'
# Concatenate 'heading' and 'body' columns for tokenization
telugu_corpus = (df['heading'] + " " + df['body']).tolist()  # Combine and convert to a list of sentences

# Step 8: Train the tokenizer
trainer = trainers.WordPieceTrainer(
    vocab_size=100000,  # Increase vocabulary size for better coverage
    special_tokens=["[PAD]", "[UNK]", "[CLS]", "[SEP]", "[MASK]"],  # Special tokens
    min_frequency=2  # Minimum frequency for a token to be included in the vocabulary
)
tokenizer.train_from_iterator(telugu_corpus, trainer=trainer)

# Step 9: Save the tokenizer
output_dir = "telugu_tokenizer"
os.makedirs(output_dir, exist_ok=True)
tokenizer.save(f"{output_dir}/telugu_wordpiece_tokenizer.json")
print(f"Tokenizer saved to {output_dir}/telugu_wordpiece_tokenizer.json")

# Step 10: Load the tokenizer
tokenizer = Tokenizer.from_file(f"{output_dir}/telugu_wordpiece_tokenizer.json")

# Step 11: Tokenize Telugu text (example with both heading and body)
example_heading = "నా పేరు రాజు."
example_body = "నేను హైదరాబాద్ నుండి వచ్చాను."
combined_text = example_heading + " " + example_body  # Combine heading and body

encoding = tokenizer.encode(combined_text)

print("Original Text:", combined_text)
print("Tokens:", encoding.tokens)
print("Token IDs:", encoding.ids)
print("Number of Tokens:", len(encoding.tokens))

# Step 12: Decode token IDs back to text
decoded_text = tokenizer.decode(encoding.ids)
print("Decoded Text:", decoded_text)