from __future__ import annotations

from collections import defaultdict


class Number:
    def __init__(self, value, row, end):
        self.value = value
        self.row = row
        self.end = end
        self.start = end - len(str(value)) + 1

    def is_adjacent(self, table):
        for row in range(self.row - 1, self.row + 2):
            if row < 0 or row >= len(table):
                continue

            for col in range(self.start - 1, self.end + 2):
                if col < 0 or col >= len(table[row]):
                    continue

                if is_symbol(table[row][col]):
                    return True

        return False

    def gears(self, table):
        gears = []
        for row in range(self.row - 1, self.row + 2):
            if row < 0 or row >= len(table):
                continue

            for col in range(self.start - 1, self.end + 2):
                if col < 0 or col >= len(table[row]):
                    continue

                if is_gear(table[row][col]):
                    gears.append((row, col))
        return gears


def read_input(filename):
    with open(filename) as f:
        return f.read()


def is_symbol(c):
    return not is_dot(c) and not is_number(c)


def is_dot(c):
    return c == "."


def is_number(c):
    return c.isdigit()


def get_number(c):
    return int(c)


def is_gear(c):
    return c == "*"


def parse_input(data):
    return data.split()


def read_numbers(table):
    numbers = []

    for row, value in enumerate(table):
        was_num = False
        digits = ""
        for col, c in enumerate(value):
            if is_number(c):
                digits += c
                was_num = True
                if col == len(value) - 1:
                    numbers.append(Number(get_number(digits), row, col))
            elif was_num:
                numbers.append(Number(get_number(digits), row, col - 1))
                digits = ""
                was_num = False

    return numbers


def calculate(data):
    # 408953 too low
    # 535158 too low
    result = 0
    table = parse_input(data)
    numbers = read_numbers(table)

    for number in numbers:
        if number.is_adjacent(table):
            result += number.value
    return result


def calculate2(data):
    result = 0
    table = parse_input(data)
    numbers = read_numbers(table)

    gears = defaultdict(list)

    def _mul(args):
        result = 1
        for arg in args:
            result *= arg
        return result

    for number in numbers:
        if num_gears := number.gears(table):
            gears[num_gears[0]].append(number.value)

    for gear in gears.values():
        if len(gear) > 1:
            result += _mul(gear)

    return result


def main():
    input_data = read_input("input.txt")
    result = calculate(input_data)
    result2 = calculate2(input_data)
    print("RESULT:", result)
    print("RESULT2:", result2)


if __name__ == "__main__":
    main()
