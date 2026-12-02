from __future__ import annotations


def read_input(filename):
    with open(filename) as f:
        return f.read()


def read_positions(data):
    result = []
    x = 1

    buffer = [0, 0]

    for cycle, line in enumerate(data.splitlines(), 1):

        if line.startswith("addx"):
            operation, offset = line.split()
            offset = int(offset)
        else:
            offset = 0

        buffer.insert(0, 0)
        if offset:
            buffer.insert(0, offset)

        if len(buffer):
            x += buffer.pop()

        result.append(x)

    last = result[-1]
    for i in reversed(buffer):
        last = last + i
        result.append(last)
    return  result

def calculate(data):
    positions = read_positions(data)
    x = 0
    samples = [20, 60, 100, 140, 180, 220]
    for sample in samples:
        x += sample * positions[sample]

    return x


def calculate2(data):
    positions = read_positions(data)
    # import pdb;pdb.set_trace()
    for index, pos in enumerate(positions):
        # print(index, pos)
        if not index % 40:
            print()
        i = index  % 40
        char = "."
        if i in [pos, pos+1, pos+2]:
            char = "#"
        print(char, end="")


def main():
    input_data = read_input("input.txt")
    result = calculate(input_data)
    result2 = calculate2(input_data)
    print("RESULT:", result)
    print("RESULT2:", result2)


if __name__ == "__main__":
    main()
