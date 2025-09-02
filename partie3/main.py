from operations import basic_ops, advanced_ops

def do_op(a: int, b: int, op: str):
    match op:
        case '+':
            return basic_ops.add(a, b)
        case '-':
            return basic_ops.subtract(a, b)
        case '*':
            return advanced_ops.multiply(a, b)
        case '/':
            return advanced_ops.safe_divide(a, b)
        case _:
            return None


print(do_op(1, 1, '+'))
print(do_op(1, 1, '-'))
print(do_op(11, 11, '*'))
print(do_op(2, 2, '/'))
print(do_op(0, 0, '/'))
