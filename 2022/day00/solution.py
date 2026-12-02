from __future__ import annotations


def read_input(filename):
    with open(filename) as f:
        return f.read()


def calculate(data):
    result = 0
    return result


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
