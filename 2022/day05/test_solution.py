from .solution import calculate, calculate2, read_stacks, read_moves

input_stacks = """[ ] [D] [ ]
[N] [C] [ ]
[Z] [M] [P]"""

input_moves = """move 1 from 2 to 1
move 3 from 1 to 3
move 2 from 2 to 1
move 1 from 1 to 2"""

def test_calculate():
    stacks = read_stacks(input_stacks, 3)
    moves = read_moves(input_moves)
    assert calculate(stacks, moves) == "CMZ"

def test_calculate2():
    stacks = read_stacks(input_stacks, 3)
    moves = read_moves(input_moves)
    assert calculate2(stacks, moves) == "MCD"
