import random
from collections import defaultdict

# Sample training text
text = "I love natural language processing and I love machine learning"

# Tokenize
words = text.split()

# Build bigram model
bigram = defaultdict(list)
for i in range(len(words) - 1):
    bigram[words[i]].append(words[i + 1])

# Function to generate text
def generate_text(start_word, length=10):
    word = start_word
    result = [word]
    for _ in range(length - 1):
        if word in bigram:
            word = random.choice(bigram[word])
            result.append(word)
        else:
            break
    return " ".join(result)

# Generate text
print(generate_text("I", 8))
