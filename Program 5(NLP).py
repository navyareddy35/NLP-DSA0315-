# Import PorterStemmer from nltk
from nltk.stem import PorterStemmer

# Create stemmer object
stemmer = PorterStemmer()

# List of words to be stemmed
words = ["running", "jumps", "easily", "flying", "studies", "happiness", "playing"]

# Perform stemming
print("Original Words  ->  Stemmed Words")
for word in words:
    stemmed_word = stemmer.stem(word)
    print(word, "->", stemmed_word)
