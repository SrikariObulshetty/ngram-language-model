from preprocess import preprocess_text
from ngram_model import NGramModel

# Read text file
with open("data/poe.txt", "r", encoding="utf-8") as f:
    text = f.read()

# Preprocess
words = preprocess_text(text)

# Train model
model = NGramModel(n=5)
model.train(words)

# Sample input prompts
seeds = [
    "the day was very",
    "i could not help",
    "there was a strange"
]

# Generate text
for seed in seeds:
    print("\nInput:", seed)
    print("Output:", model.generate(seed))
