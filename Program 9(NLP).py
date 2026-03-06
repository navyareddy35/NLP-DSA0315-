import re

patterns = [
    (r'.*ing$', 'VBG'),        
    (r'.*ed$', 'VBD'),         
    (r'.*es$', 'VBZ'),      
    (r'.*ould$', 'MD'),        
    (r'.*\'s$', 'NN$'),        
    (r'.*s$', 'NNS'),          
    (r'^-?[0-9]+(\.[0-9]+)?$', 'CD'),  
    (r'.*', 'NN')              
]

def regex_pos_tagger(sentence):
    words = sentence.split()
    tagged_sentence = []

    for word in words:
        for pattern, tag in patterns:
            if re.match(pattern, word):
                tagged_sentence.append((word, tag))
                break

    return tagged_sentence

sentence = "The boys are playing games and completed tasks in 2024"

result = regex_pos_tagger(sentence)


for word, tag in result:
    print(f"{word} -> {tag}")
