from __future__ import annotations

from collections import  defaultdict

stacks = []

def read_stacks(stacks_data, cranes):
    data = defaultdict(list)
    lines = stacks_data.split("\n")
    row = 0
    for line in lines:
        crane_num = 0
        for crane_idx in range(1, cranes*4, 4):
            crane_num += 1
            item = lines[row][crane_idx]
            if item.strip():
                data[crane_num].append(item)
        row += 1
    return data


def read_moves(moves_data):
    data = []
    for line in moves_data.split("\n"):
        _move, x, _from, y, _to, z = line.split()
        x, y, z = int(x), int(y), int(z)
        data.append((x, y, z))
    return data


def move_to(stacks, from_, to):
    item = stacks[from_].pop(0)
    stacks[to].insert(0, item)


def move_many(stacks, num, from_, to):
    pack = []
    for i in range(num):
        pack.append(stacks[from_].pop(0))
    for item in reversed(pack):
        stacks[to].insert(0, item)


def read_result(stacks):
    result = ""
    for key in sorted(stacks.keys()):
        if stacks[key]:
            result += stacks[key][0]
    return result


def calculate(stacks, moves):
    for move in moves:
        for i in range(move[0]):
            move_to(stacks, move[1], move[2])
    return read_result(stacks)


def calculate2(stacks, moves):
    for move in moves:
        move_many(stacks, move[0], move[1], move[2])
    return read_result(stacks)


def main():
    with open("stacks.txt") as f:
        stacks = read_stacks(f.read(), 9)
    with open("input.txt") as f:
        moves = read_moves(f.read())
    result = calculate(stacks, moves)
    print("RESULT:", result)

    with open("stacks.txt") as f:
        stacks = read_stacks(f.read(), 9)
    with open("input.txt") as f:
        moves = read_moves(f.read())
    result2 = calculate2(stacks, moves)
    print("RESULT2:", result2)


if __name__ == "__main__":
    main()
