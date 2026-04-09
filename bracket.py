def isbalanced(brackets):
    open = {"("}
    closed = {")"}
    stack = []
    for b in brackets:
        if b in open:
            stack.append(b)
        elif b in closed:
            if not stack:
                return False
            if stack[-1] in open:
                del stack[-1]
            else:
                return False
        else:
            raise ValueError(
                "String needs to have open brackets exclusively!"
            )
    return not stack


print(isbalanced("(()())"))
print(isbalanced("()"))
print(isbalanced(")"))
