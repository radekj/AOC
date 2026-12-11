ROBOT = "@"
SHELTER = "S"
TILE = "."
CRYSTAL = "#"


def get_raw_input(filename="input.txt"):
    with open(filename, "r") as f:
        return f.read().strip().split()


def get_maps():
    data = get_raw_input()
    maps = []
    start_index = 0

    while start_index <= len(data):
        try:
            start = data[start_index]
        except IndexError:
            break

        stop_index = data.index(start, start_index + 1)
        maps.append(data[start_index : stop_index + 1])
        start_index = stop_index + 1

    return maps


def get_points(map_, point_type):
    coords = []
    for i, row in enumerate(map_):
        for j, point in enumerate(row):
            if point == point_type:
                coords.append((i, j))
    return coords


def get_robots(map_):
    return get_points(ROBOT)


def find_possible_next_steps(map_, position):
    possible_steps = []

    for x in (-1, 0, 1):
        for y in (-1, 0, 1):
            if abs(x) == abs(y):
                continue
            try:
                next_x, next_y = position[0] + x, position[1] + y
                possible_step = map_[next_x][next_y]
            except IndexError:
                continue

            if possible_step in (TILE, SHELTER):
                possible_steps.append((next_x, next_y))
    return possible_steps


def find_shelter(map_, robot):
    visited = []
    shelter_paths = []

    def walk(map_, position, path=0):
        possible_next_steps = find_possible_next_steps(map_, position)
        for next_step in possible_next_steps:
            if next_step in visited:
                continue

            visited.append(next_step)
            if map_[next_step[0]][next_step[1]] == SHELTER:
                path += 1
                shelter_paths.append(path)
                break

            current_path = path
            path += 1
            walk(map_, next_step, path)
            path = current_path

        if shelter_paths:
            return min(shelter_paths)

        return 0

    return walk(map_, robot)


def count_steps(map_):
    steps = 0
    robots = get_points(map_, ROBOT)

    for robot in robots:
        steps += find_shelter(map_, robot)

    return steps


def solution1():
    steps = 1
    maps = get_maps()

    for map_ in maps:
        steps *= count_steps(map_)

    return steps


def solution2():
    data = get_raw_input()
    return 2


def main():
    result1 = solution1()
    print(result1)

    result2 = solution2()
    print(result2)


if __name__ == "__main__":
    main()
