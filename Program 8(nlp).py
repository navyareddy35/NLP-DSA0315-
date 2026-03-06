import nltk
import random
from collections import defaultdict, Counter

nltk.download('brown')
nltk.download('punkt')

from nltk.corpus import brown

tagged_words = brown.tagged_words()

word_tag_counts = defaultdict(Counter)
for word, tag in tagged_words:
    word_tag_counts[word.lower()][tag] += 1

word_tag_probs = {}
for word, tag_counts in word_tag_counts.items():
    total = sum(tag_counts.values())
    tags = list(tag_counts.keys())
    probs = [count / total for count in tag_counts.values()]
    word_tag_probs[word] = (tags, probs)

def stochastic_pos_tag(sentence):
    words = nltk.word_tokenize(sentence)
    tagged_output = []

    for word in words:
        word_lower = word.lower()

        if word_lower in word_tag_probs:
            tags, probs = word_tag_probs[word_lower]
            chosen_tag = random.choices(tags, probs)[0]  
        else:
            chosen_tag = "NN"

        tagged_output.append((word, chosen_tag))

    return tagged_output

sentence = "The dog runs fast"
print(stochastic_pos_tag(sentence))
