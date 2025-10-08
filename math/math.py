

def add(a: int, b: int) -> int:
    """
       To Add Two Numbers
    """
    return a + b

def sub(a: int, b: int) -> int:
    """
       To subract Two Numbers
    """
    return a - b

def mult(a: int, b: int) -> int:
    """
       To multiple Two Numbers
    """

    return a * b

def div(a: int, b: int) -> float:
    """
       To Divided Two Numbers
    """

    return a / b

def mod(a: int, b: int) -> float:
    """
       To Modulo Two Numbers
    """
    return a // b

def exp(a: int) -> int:
    """
       To find Exponentiation Numbers
    """
    return a ** a

def root(root: str, a: float, n: float = None) -> float:
    """
       To find square,cube and nth root of numbers
       square root = sp
       cube root = cb
       nth root = nth
    """
    if root == "sq":
        return a ** 0.5
    elif root == "cb":
        return a ** (1/3)
    elif root == "nth":
        if n is None:
            raise ValueError("Please provide a value for n when using 'nth' root")
        return a ** (1/n)
    else:
        raise ValueError("Unsupported root type")


