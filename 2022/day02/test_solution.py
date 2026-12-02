from .solution import calculate, calculate2

input_s = """A Y
B X
C Z"""


def test_calculate():
    assert calculate(input_s) == 15

def test_calculate2():
    assert calculate2(input_s) == 12
