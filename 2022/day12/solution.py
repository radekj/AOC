from __future__ import annotations
from copy import  copy

def read_input(filename):
    with open(filename) as f:
        return f.read()


def traverse(ter, pos, end, visited):
    maxy = len(ter) - 1
    maxx = len(ter[0]) - 1

    if pos == end:
        return end

    current_val = ter[pos[0]][pos[1]]

    if current_val not in "ES":
        current_val = ord(current_val)
    else:
        current_val = 999

    all_possible = [
        [pos[0] + 1, pos[1]],
        [pos[0] - 1, pos[1]],
        [pos[0], pos[1] + 1],
        [pos[0], pos[1] - 1],
    ]

    possible = [(x, y) for x, y in all_possible if maxy >= y >= 0  and  maxx >= x >= 0 and (x, y) not in visited]
    import pdb;pdb.set_trace()
    for i in possible:
        next_pos_letter = ter[i[0]][i[1]]
        next_pos_val = ord(next_pos_letter)
        if next_pos_val - current_val <= 1:
            pos = i

            print("I:", i, "CHAR:", next_pos_letter, "possible:", possible)

            next_visited = copy(visited)
            next_visited.append(pos)

            pos = traverse(ter, pos, end, next_visited)

    return pos


def calculate(data):
    result = 0

    ter = []
    for line in data.splitlines():
        ter.append(list(line))

    start = [0, 0]
    end = [0, 0]
    for i, line in enumerate(ter):
        for j, symb in enumerate(line):
            if symb == "S":
                start = [i, j]
            elif symb == "E":
                end = [i, j]

    pos = start
    visited = [start]
    steps = 0

    pos = traverse(ter, pos, end, visited)
    print("STEPS:", steps)

    return steps


def calculate2(data):
    result = 0
    return result


def main():
    input_data = read_input("input.txt")
    result = calculate(input_data)
    result2 = calculate2(input_data)
    print("RESULT:", result)
    print("RESULT2:", result2)


if __name__ == "__main__":
    main()
