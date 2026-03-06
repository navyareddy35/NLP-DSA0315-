def initial_tagging(words):
    tags = []
    for word in words:
        if word.lower() in ['a', 'an', 'the']:
            tags.append((word, 'DT'))
        elif word.lower() in ['is', 'am', 'are', 'was', 'were']:
            tags.append((word, 'VB'))
        else:
            tags.append((word, 'NN'))  # Default tag
    return tags


def apply_transformation_rules(tagged_words):
    transformed = tagged_words.copy()
    
    for i in range(len(transformed)):
        word, tag = transformed[i]

        if i > 0 and transformed[i-1][0].lower() == 'to' and tag == 'NN':
            transformed[i] = (word, 'VB')

        if word.lower().endswith('ing'):
            transformed[i] = (word, 'VBG')

        if word.lower().endswith('ed'):
            transformed[i] = (word, 'VBD')

    return transformed

sentence = "I want to play cricket and completed training"
words = sentence.split()

initial_tags = initial_tagging(words)

final_tags = apply_transformation_rules(initial_tags)

print("Initial Tagging:")
print(initial_tags)

print("\nAfter Applying Transformation Rules:")
print(final_tags)
