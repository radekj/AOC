from __future__ import annotations


def read_input(filename):
    with open(filename) as f:
        return f.read()


def calculate(data):
    result = 0
    d = [i for i in range(1,100)]
    for line in data.split():
        part1, part2 = line.split(",")
        x, y = part1.split("-")
        a, b = part2.split("-")
        one = set(d[int(x) -1:int(y)])
        two = set(d[int(a) -1:int(b)])
        if one and two:
            if one.issubset(two) or two.issubset(one):
                result += 1
    return result


def calculate2(data):
    result = 0
    d = [i for i in range(1,100)]
    for line in data.split():
        part1, part2 = line.split(",")
        x, y = part1.split("-")
        a, b = part2.split("-")
        one = set(d[int(x) -1:int(y)])
        two = set(d[int(a) -1:int(b)])
        if one and two:
            if one.intersection(two):
                print(one)
                print(two)
                result += 1
    return result


def main():
    input_data = read_input("input.txt")
    result = calculate(input_data)
    result2 = calculate2(input_data)
    print("RESULT:", result)
    print("RESULT2:", result2)


if __name__ == "__main__":
    main()
