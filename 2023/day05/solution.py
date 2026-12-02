from __future__ import annotations


class Mapper:
    def __init__(self, name, dest, maps) -> None:
        self.name = name
        self.dest = dest
        self.maps = maps


def read_input(filename):
    with open(filename) as f:
        return f.read()


def parse_data(data):
    parsed = {}
    data = data.split("\n")
    current_item = None
    for item in data:
        if not item:
            continue
        if item.endswith(":"):
            current_item = item.replace(" map:", "").replace(":", "")
            parsed[current_item] = []
        else:
            parsed[current_item].append([int(x) for x in item.split(" ")])

    import pdb; pdb.set_trace()  # fmt: skip
    return parsed


def calculate(data):
    result = 0
    paths = []
    data = parse_data(data)
    for seed in data["seeds"][0]:
        import pdb; pdb.set_trace()  # fmt: skip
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
