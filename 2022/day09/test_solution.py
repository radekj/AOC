from .solution import calculate, calculate2

input_s = """R 4
U 4
L 3
D 1
R 4
D 1
L 5
R 2"""

input_2 = """R 5
U 8
L 8
D 3
R 17
D 10
L 25
U 20"""

# input_2 = """R 4
# U 4
# L 3
# D 1
# R 4
# D 1
# L 5
# R 2"""


def test_calculate():
    assert calculate(input_s) == 13

def test_calculate2():
    assert calculate2(input_2) == 36
