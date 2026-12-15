def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def test_addition():
    assert add(10, 20) == 30


def test_subtraction():
    assert subtract(20, 10) == 10


def test_multiplication():
    assert multiply(5, 5) == 25


def test_division():
    assert divide(20, 5) == 4


def test_division_by_zero():
    try:
        divide(10, 0)
    except ValueError as error:
        assert str(error) == "Cannot divide by zero"
    else:
        assert False, "Expected ValueError"
