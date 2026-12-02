from __future__ import annotations

import string

def read_input(filename):
    with open(filename) as f:
        return f.read()


def calculate(data):
    result = 0
    for line in data.split():
        half_length = len(line) // 2
        part1, part2 = line[:half_length], line[half_length:]
        common_char = "".join(set(part1).intersection(part2))
        if common_char.islower():
            index = string.ascii_lowercase.index(common_char) + 1
        else:
            index = string.ascii_uppercase.index(common_char) + 1 + 26
        result += index
    return result


def calculate2(data):
    result = 0
    all_lines = data.split()
    for part1, part2, part3 in zip(*[iter(all_lines)]*3):

        common_char = "".join(set(part1).intersection(part2).intersection(part3))

        if common_char.islower():
            index = string.ascii_lowercase.index(common_char) + 1
        else:
            index = string.ascii_uppercase.index(common_char) + 1 + 26
        result += index
    return result

def main():
    input_data = read_input("input.txt")
    result = calculate(input_data)
    result2 = calculate2(input_data)
    print("RESULT:", result)
    print("RESULT2:", result2)

if __name__ == "__main__":
    main()
