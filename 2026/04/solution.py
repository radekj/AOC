def get_raw_input(filename="input.txt"):
    with open(filename, "r") as f:
        return f.read().strip()


def solution1():
    data = get_raw_input()
    return "Not implemented " + data


def solution2():
    data = get_raw_input("input2.txt")
    return "Not implemented " + data


def main():
    result1 = solution1()
    print(result1)

    result2 = solution2()
    print(result2)


if __name__ == "__main__":
    main()
