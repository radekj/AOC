from .solution import calculate, max_calories, top_3

input_s = """1000
2000
3000

4000

5000
6000

7000
8000
9000

10000"""

def test_calculate():
    assert calculate(input_s) == [6000, 4000, 11000, 24000, 10000]

def test_max_calories():
    assert max_calories(calculate(input_s)) == 24000

def test_top_3():
    assert top_3(calculate(input_s)) == 45000
