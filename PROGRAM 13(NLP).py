import nltk
from nltk import CFG
from nltk.parse import ChartParser
grammar = CFG.fromstring("""
S -> NP VP
NP -> Det N
VP -> V NP
Det -> 'the'
N -> 'cat' | 'dog'
V -> 'chased' | 'saw'
""")

sentence = "the cat chased the dog".split()

parser = ChartParser(grammar)

for tree in parser.parse(sentence):
    tree.pretty_print()   
    tree.draw()           
