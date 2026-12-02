from .solution import calculate, calculate2

input_s = """Sabqponm
abcryxxl
accszExk
acctuvwj
abdefghi"""


def test_calculate():
    assert calculate(input_s) == 31

def test_calculate2():
    assert calculate2(input_s) == 0
