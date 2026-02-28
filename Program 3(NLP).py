import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer, WordNetLemmatizer

# Download required resources (run once)
nltk.download('punkt')
nltk.download('wordnet')

# Input text
text = input("Enter a sentence: ")

# Tokenization
words = word_tokenize(text)
print("Tokens:", words)

# Stemming
ps = PorterStemmer()
stems = [ps.stem(word) for word in words]
print("Stemming:", stems)

# Lemmatization
lemmatizer = WordNetLemmatizer()
lemmas = [lemmatizer.lemmatize(word) for word in words]
print("Lemmatization:", lemmas)
