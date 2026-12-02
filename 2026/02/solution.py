from collections import deque

ORDER = "roygbv"


def count_distance(dq, next_color):
    if dq[0] == next_color:
        return len(ORDER)

    distance = 0
    while dq[0] != next_color:
        dq.rotate(-1)
        distance += 1
    return distance


def rearrange(program):

    def _compare(x):
        weights = {"r": 0, "o": 5, "y": 4, "g": 3, "b": 2, "v": 1}
        return weights[x]

    new_program = sorted(list(program), key=_compare)
    return new_program


def get_raw_input(filename="input.txt"):
    with open(filename, "r") as f:
        return f.read()


def solution1(program):
    dq = deque(ORDER)
    distance = 0

    for next_color in program:
        distance += count_distance(dq, next_color)

    return distance


def solution2(program):
    new_program = rearrange(program)
    return solution1(new_program)


def main():
    program = get_raw_input().strip()

    result1 = solution1(program)
    print(result1)

    result2 = solution2(program)
    print(result2)


if __name__ == "__main__":
    main()
