import nltk
from nltk import CFG
from nltk.parse import ChartParser
grammar = CFG.fromstring("""
S -> NP_SG VP_SG | NP_PL VP_PL
NP_SG -> 'he' | 'she' | 'cat'
NP_PL -> 'they' | 'cats'
VP_SG -> 'runs' | 'eats'
VP_PL -> 'run' | 'eat'
""")

sentence = input("Enter a sentence: ").split()

parser = ChartParser(grammar)

valid = False
for tree in parser.parse(sentence):
    valid = True
    print("Sentence is grammatically correct")

if not valid:
    print("Sentence is incorrect")
