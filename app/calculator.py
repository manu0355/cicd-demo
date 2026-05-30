def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(base: float, exp: float) -> float:
    """NEW function — not tested yet!"""
    return base**exp


def square_root(n: float) -> float:
    """NEW function — not tested yet!"""
    if n < 0:
        raise ValueError("Cannot take square root of negative number")
    return n**0.5
