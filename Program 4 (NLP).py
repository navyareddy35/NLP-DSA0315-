def plural_fsm(noun):
    state = "START"

    # Check noun ending and move to appropriate state
    if noun.endswith(("s", "x", "z", "ch", "sh")):
        state = "ADD_ES"
    elif noun.endswith("y") and noun[-2] not in "aeiou":
        state = "Y_TO_IES"
    else:
        state = "ADD_S"

    # Generate plural based on state
    if state == "ADD_ES":
        return noun + "es"
    elif state == "Y_TO_IES":
        return noun[:-1] + "ies"
    elif state == "ADD_S":
        return noun + "s"


# Test the FSM
word = input("Enter a noun: ")
print("Plural form:", plural_fsm(word))
