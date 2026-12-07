from collections import defaultdict


def get_raw_input(filename="input.txt"):
    with open(filename, "r") as f:
        return f.read().split("\n")


def parse_locations(data):
    IS_AT_KEYWORD = "is at"
    FROM_KEYWORD = "from"
    BETWEEN_KEYWORD = "is between"
    is_at = {}
    is_from = defaultdict(list)
    is_between = {}

    for instr in data:
        if IS_AT_KEYWORD in instr:
            key, coords = instr.split(IS_AT_KEYWORD)
            a, b = coords.split(",")
            is_at[key.strip()] = (int(a.strip()), int(b.strip()))

        elif FROM_KEYWORD in instr:
            part1, relative = instr.split(FROM_KEYWORD)
            key, coords = part1.split("is")
            a, b = coords.split(",")

            key = key.strip()
            relative = relative.strip()
            a = int(a.strip())
            b = int(b.strip())

            is_from[key].append((relative, (a, b)))
            is_from[relative].append((key, (-a, -b)))

        elif BETWEEN_KEYWORD in instr:
            key, coords = instr.split(BETWEEN_KEYWORD)
            a, b = coords.split("and")
            is_between[key.strip()] = (a.strip(), b.strip())

    return is_at, is_from, is_between


is_at, is_from, is_between = parse_locations(get_raw_input("input.txt"))


def _find(point, visited=None):

    if point in is_at:
        return is_at[point]

    elif point in is_between:
        point_a, point_b = is_between[point]
        x_a, y_a = _find(point_a, visited=visited)
        x_b, y_b = _find(point_b, visited=visited)
        return ((x_a + x_b) / 2, (y_a + y_b) / 2)

    elif point in is_from:
        for point_a, relative_from in is_from[point]:
            if point_a in visited:
                continue
            break

        visited.append(point_a)
        x_a, y_a = _find(point_a, visited=visited)
        return x_a + relative_from[0], y_a + relative_from[1]


def solution1():
    visited = []
    return _find("SHOVEL", visited)


def solution2():
    visited = []
    return _find("X", visited)


def main():
    result1 = solution1()
    print(int(result1[0]), int(result1[1]))

    result2 = solution2()
    print(int(result2[0]), int(result2[1]))


if __name__ == "__main__":
    main()
