import nltk

# Download required resources (run once only)
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger_eng')

# Input text
text = "Natural language processing is very interesting"

# Tokenize
words = nltk.word_tokenize(text)

# POS tagging
pos_tags = nltk.pos_tag(words)

# Output
print(pos_tags)
