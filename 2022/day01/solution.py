from __future__ import annotations

def read_input(filename):
    with open(filename) as f:
        return f.read()


def calculate(data):
    result = []
    current_sum = 0
    for item in data.splitlines():
        try:
            current_num = int(item)
            current_sum += int(item)
        except ValueError:
            result.append(current_sum)
            current_sum = 0
            continue
    result.append(current_sum)
    return result


def max_calories(numbers):
    return max(numbers)


def top_3(numbers):
    return sum(sorted(numbers)[-3:])


def main():
    input_data = read_input("input.txt")
    result = calculate(input_data)
    print("MAX:", max_calories(result))
    print("TOP 3 SUM:", top_3(result))

if __name__ == "__main__":
    main()
