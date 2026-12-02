from .solution import calculate, calculate2

input_s = """467..114..
...*......
..35..633.
......#...
617*......
.....+.58.
..592.....
......755.
...$.*....
.664.598.."""


def test_calculate():
    assert calculate(input_s) == 4361


def test_calculate2():
    assert calculate2(input_s) == 467835
