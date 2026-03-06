grammar = {
    'S': [['a', 'S', 'b'], []]   # S → aSb | ε
}

def earley_parser(input_string):
    n = len(input_string)
    chart = [[] for _ in range(n + 1)]
    
    chart[0].append(('S', [], grammar['S'][0], 0))

    for i in range(n + 1):
        for state in chart[i]:
            lhs, seen, unseen, start = state

            if unseen:
                next_symbol = unseen[0]

                if next_symbol in grammar:
                    for rule in grammar[next_symbol]:
                        new_state = (next_symbol, [], rule, i)
                        if new_state not in chart[i]:
                            chart[i].append(new_state)

                else:  
                    if i < n and next_symbol == input_string[i]:
                        chart[i+1].append((lhs, seen+[next_symbol], unseen[1:], start))

            else:
                for st in chart[start]:
                    l, s, u, st_pos = st
                    if u and u[0] == lhs:
                        new_state = (l, s+[lhs], u[1:], st_pos)
                        if new_state not in chart[i]:
                            chart[i].append(new_state)

    for state in chart[n]:
        if state[0] == 'S' and not state[2] and state[3] == 0:
            return "String Accepted"
    
    return "String Rejected"

input_string = list("aabb")

print(earley_parser(input_string))
