from operator import add, pow, mul
from functools import partial

# from gmpy2 import mpz
# from numpy import int_, intc, ulonglong, short

from .solution import calculate, calculate2, Monkey

rep = int

input_s = [
    Monkey([rep(i) for i in [79, 98]], partial(mul , rep(19)), rep(23), rep(2), rep(3)),
    Monkey([rep(i) for i in [54, 65, 75, 74]], partial(add, rep(6)), rep(19), rep(2), rep(0)),
    Monkey([rep(i) for i in [79, 60, 97]], partial(lambda p, x: pow(x, p), rep(2)), rep(13), rep(1), rep(3)),
    Monkey([rep(i) for i in [74]], partial(add , rep(3)), rep(17), rep(0), rep(1)),
]

# def test_calculate():
#     assert calculate(input_s) == 10605

def test_calculate2():
    assert calculate2(input_s) == [52166, 47830, 1938, 52013]
