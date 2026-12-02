from __future__ import annotations


def read_input(filename):
    with open(filename) as f:
        return f.read()


def calculate(data):
    result = 0
    window_size = 4
    for i in range(len(data) - window_size + 1):
        part = data[i: i + window_size]
        print(part)
        if len(set(part)) == window_size:
            result = i + window_size
            break
    return result


def calculate2(data):
    result = 0
    window_size = 14
    for i in range(len(data) - window_size + 1):
        part = data[i: i + window_size]
        print(part)
        if len(set(part)) == window_size:
            result = i + window_size
            break
    return result


def main():
    input_data = read_input("input.txt")
    result = calculate(input_data)
    print("RESULT:", result)
    result2 = calculate2(input_data)
    print("RESULT2:", result2)


if __name__ == "__main__":
    main()
