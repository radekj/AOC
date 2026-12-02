from __future__ import annotations


def read_input(filename):
    with open(filename) as f:
        return f.read()


def calculate(data):
    current_sum = 0
    for line in data.splitlines():
        digits = [i for i in line if i.isdigit()]
        current_sum += int("".join((digits[0], digits[-1])))
    return current_sum


def calculate2(data):
    digit_names = [
        "1",
        "2",
        "3",
        "4",
        "5",
        "6",
        "7",
        "8",
        "9",
        "one",
        "two",
        "three",
        "four",
        "five",
        "six",
        "seven",
        "eight",
        "nine",
    ]
    result = 0

    for line in data.splitlines():
        all_digits = []

        for digit, digit_name in enumerate(digit_names, start=1):
            idx1 = line.find(digit_name)
            idx2 = line.rfind(digit_name)
            for idx in (idx1, idx2):
                if idx > -1:
                    digit = digit % 9
                    if digit == 0:
                        digit = 9
                    all_digits.append((digit, idx))
        all_digits.sort(key=lambda x: x[1])

        line_part = int(
            "".join(
                (
                    str(all_digits[0][0]),
                    str(all_digits[-1][0]),
                )
            )
        )
        # print(line, line_part)
        # import pdb; pdb.set_trace()
        result += line_part
    return result


def main():
    input_data = read_input("input.txt")
    # result = calculate(input_data)
    result = calculate2(input_data)
    print(result)


if __name__ == "__main__":
    main()
