
grammar = {
    "S": [["a", "A"]],
    "A": [["b"]]
}

input_string = ["a", "b"]
pos = 0

def parse(symbol):
    global pos
    if symbol not in grammar:   # terminal
        if pos < len(input_string) and input_string[pos] == symbol:
            pos += 1
            return True
        return False
    
    for rule in grammar[symbol]:
        temp = pos
        valid = True
        for sym in rule:
            if not parse(sym):
                valid = False
                break
        if valid:
            return True
        pos = temp
    return False

if parse("S") and pos == len(input_string):
    print("String Accepted")
else:
    print("String Rejected")
