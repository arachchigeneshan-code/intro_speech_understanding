'''
This homework defines one method, called "arithmetic".
that method, type `help homework2.arithmetic`.
'''

def arithmetic(x, y):
    """
    Modify this code so that it performs one of four possible functions.
    """
    if isinstance(x, str) and isinstance(y, str):
        return x + y

    elif isinstance(x, float) and isinstance(y, str):
        return str(x) + y

    elif isinstance(x, str) and isinstance(y, float):
        return x * int(y)

    elif isinstance(x, float) and isinstance(y, float):
        return x * y

    return 0


