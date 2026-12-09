def to_infix(s):
    stack = []
    for word in s.split():
        if word in ["+", "-", "*", "/"]:
            b = stack.pop()
            a = stack.pop()
            stack.append("( " + a + " " + word + " " + b + " )")
        else:
            stack.append(word)
    return stack.pop()

def to_postfix(s):
    stack = []
    result = []
    for word in s.split():
        if word == "(":
            pass
        elif word in ["+", "-", "*", "/"]:
            stack.append(word)
        elif word == ")":
            result.append(stack.pop())
        else:
            result.append(word)
    return " ".join(result)
