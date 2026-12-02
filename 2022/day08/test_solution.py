from .solution import calculate, calculate2

input_s = """30373
25512
65332
33549
35390"""


# def test_calculate():
#     assert calculate(input_s) == 21

def test_calculate2():
    assert calculate2(input_s) == 8
