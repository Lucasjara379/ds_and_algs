def evaluate_postfix(postfix_expr):
    num_stack = []
    postfix_list = postfix_expr.split(' ')
    for token in postfix_list:
        if token in '0123456789':
            num_stack.append(token)
        elif token == '+':
            a, b = int(num_stack.pop()), int(num_stack.pop())
            num_stack.append(a + b)
        elif token == '-':
            a, b = int(num_stack.pop()), int(num_stack.pop())
            num_stack.append(a - b)
        elif token == '/':
            a, b = int(num_stack.pop()), int(num_stack.pop())
            num_stack.append(a / b)
        elif token == '*':
            a, b = int(num_stack.pop()), int(num_stack.pop())
            num_stack.append(a * b)
    return num_stack[0]


def postfix_to_infix(expr):
    num_stack = []
    postfix_list = expr.split(' ')
    output = []
    for token in postfix_list:
        if token in '0123456789':
            num_stack.append(token)
        else:
            a, b = num_stack.pop(), num_stack.pop()
            for t in [a, token, b]:
                output.append(t)
    output_str = output.join(' ')
    return output_str


print(postfix_to_infix('3 2 + 6 *'))