def get_raw_input(filename="input.txt"):
    with open(filename, "r") as f:
        return f.read().split()


def get_point(data, i, j):
    if i < 0 or j < 0:
        return "#"
    try:
        return data[i][j]
    except IndexError:
        return "#"


def do_update(board, i, j, new):
    current = get_point(board, i, j)
    updated = False
    if new != current:
        board[i][j] = new
        updated = True
    return updated


def get_neighbours(board, i, j):
    current = get_point(board, i, j)
    left = get_point(board, i, j - 1)
    right = get_point(board, i, j + 1)
    up = get_point(board, i - 1, j)
    down = get_point(board, i + 1, j)
    return current, left, right, up, down


def fill_board(board):
    should_update = True

    while should_update:
        should_update = False

        block_right = ("#", "|", "J", "7")
        block_left = ("#", "|", "L", "F")
        block_down = ("#", "-", "L", "J")
        block_up = ("#", "-", "F", "7")
        open_right = ("-", "F", "L")
        open_left = ("-", "7", "J")
        open_down = ("|", "F", "7")
        open_up = ("|", "J", "L")

        for i, row in enumerate(board):
            for j, point in enumerate(row):
                current, left, right, up, down = get_neighbours(board, i, j)

                if current == "#":
                    continue

                if (left in block_right and up in block_down) or (
                    right in open_left and down in open_up
                ):
                    should_update |= do_update(board, i, j, "F")

                elif (right in block_left and up in block_down) or (
                    left in open_right and down in open_up
                ):
                    should_update |= do_update(board, i, j, "7")

                elif (left in block_right and down in block_up) or (
                    right in open_left and up in open_down
                ):
                    should_update |= do_update(board, i, j, "L")

                elif (right in block_left and down in block_up) or (
                    left in open_right and up in open_down
                ):
                    should_update |= do_update(board, i, j, "J")

                current, left, right, up, down = get_neighbours(board, i, j)

                if current == ".":
                    if (up in open_down and down in open_up) or (
                        up not in block_down
                        and down not in block_up
                        and (left in block_right and right in block_left)
                    ):
                        should_update |= do_update(board, i, j, "|")

                    if (left in open_right and right in open_left) or (
                        left not in block_right
                        and right not in block_left
                        and (down in block_up and up in block_down)
                    ):
                        should_update |= do_update(board, i, j, "-")

    return board


def count_printing_time(board):
    raw_print_times = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    time = 0

    for i, row in enumerate(board):
        for j, point in enumerate(row):
            current = get_point(board, i, j)
            if current not in raw_print_times:
                continue
            factor = 1 + i + j * 1000
            current_time = factor * raw_print_times[current]
            time += current_time

    return time


def read_board(data):
    board = []
    for row in data:
        temp = []
        for point in row:
            temp.append(point)
        board.append(temp)
    return board


def print_board(board):
    for row in board:
        print("".join(row))


def is_fixed(board):
    for row in board:
        if any(i == "." for i in row):
            return False
    return True


def block_neighbours(neighbours, point):
    positions = ("left", "up", "right", "down")

    cant_touch = {
        "left": {
            "F": ("|", "F", "L"),
            "L": ("|", "F", "L"),
            "J": ("-", "J", "7"),
            "7": ("-", "J", "7"),
            "-": ("|", "F", "L"),
            "|": ("-", "J", "7"),
            "#": ("-", "J", "7"),
        },
        "up": {
            "F": ("-", "7", "F"),
            "L": ("|", "J", "L"),
            "J": ("|", "J", "L"),
            "7": ("-", "7", "F"),
            "-": ("|", "J", "L"),
            "|": ("-", "7", "F"),
            "#": ("|", "J", "L"),
        },
        "right": {
            "F": ("-", "L", "F"),
            "L": ("-", "L", "F"),
            "J": ("|", "J", "7"),
            "7": ("|", "J", "7"),
            "-": ("|", "J", "7"),
            "|": ("-", "L", "F"),
            "#": ("-", "L", "F"),
        },
        "down": {
            "F": ("|", "F", "7"),
            "L": ("-", "L", "J"),
            "J": ("-", "L", "J"),
            "7": ("|", "F", "7"),
            "-": ("|", "F", "7"),
            "|": ("-", "L", "J"),
            "#": ("|", "F", "7"),
        },
    }

    for position, neighbour in zip(positions, neighbours):
        if neighbour == ".":
            continue
        if point in cant_touch[position][neighbour]:
            return True
    return False


def is_possible(board, point_coords, point_type):
    _, left, right, up, down = get_neighbours(board, point_coords[0], point_coords[1])
    neighbours = (left, up, right, down)
    return not block_neighbours(neighbours, point_type)


def find_possible(board, i, j):
    block_right = ("#", "|", "J", "7")
    block_left = ("#", "|", "L", "F")
    block_down = ("#", "-", "L", "J")
    block_up = ("#", "-", "F", "7")
    open_right = ("-", "F", "L", ".")
    open_left = ("-", "7", "J", ".")
    open_down = ("|", "F", "7", ".")
    open_up = ("|", "J", "L", ".")

    possible = []

    _, left, right, up, down = get_neighbours(board, i, j)
    neighbours = (left, up, right, down)

    if (
        (left in block_right and up in block_down)
        or (right in open_left and down in open_up)
    ) and not block_neighbours(neighbours, "F"):
        possible.append("F")

    if (
        (right in block_left and up in block_down)
        or (left in open_right and down in open_up)
    ) and not block_neighbours(neighbours, "7"):
        possible.append("7")

    if (
        (left in block_right and down in block_up)
        or (right in open_left and up in open_down)
    ) and not block_neighbours(neighbours, "L"):
        possible.append("L")

    if (
        (right in block_left and down in block_up)
        or (left in open_right and up in open_down)
    ) and not block_neighbours(neighbours, "J"):
        possible.append("J")

    if (
        (up in open_down and down in open_up)
        or (
            up not in block_down
            and down not in block_up
            and (left in block_right and right in block_left)
        )
    ) and not block_neighbours(neighbours, "|"):
        possible.append("|")

    if (
        (left in open_right and right in open_left)
        or (
            left not in block_right
            and right not in block_left
            and (down in block_up and up in block_down)
        )
    ) and not block_neighbours(neighbours, "-"):
        possible.append("-")

    return possible


def get_next_position(prev_position, current_position, current_trace):
    x, y = current_position[0], current_position[1]

    if current_trace == "F":
        next_positions = [(x, y + 1), (x + 1, y)]
    elif current_trace == "L":
        next_positions = [(x - 1, y), (x, y + 1)]
    elif current_trace == "J":
        next_positions = [(x, y - 1), (x - 1, y)]
    elif current_trace == "7":
        next_positions = [(x, y - 1), (x + 1, y)]
    elif current_trace == "|":
        next_positions = [(x + 1, y), (x - 1, y)]
    elif current_trace == "-":
        next_positions = [(x, y - 1), (x, y + 1)]

    next_position = [i for i in next_positions if i != prev_position][0]

    return next_position


def fix_board(board):
    start, current = (0, 0), (0, 1)
    visited = [start, current]

    def walk(board, prev_position, position, visited):
        current_trace = board[position[0]][position[1]]

        print("\n")
        print(position, current_trace)
        print_board(board)
        print("\n")

        if current_trace == ".":
            possible_traces = find_possible(board, *position)

            if not possible_traces:
                return

            for next_trace in possible_traces:
                print(next_trace)

                temp_board = board.copy()
                temp_visited = visited.copy()
                temp_board[position[0]][position[1]] = next_trace
                next_position = get_next_position(prev_position, position, next_trace)
                walk(temp_board, position, next_position, temp_visited)

        else:
            next_position = get_next_position(prev_position, position, current_trace)

            if is_fixed(board) or next_position in visited or next_position == "#":
                return

            visited.append(next_position)
            walk(board, position, next_position, visited)

    walk(board, start, current, visited)

    return board


def solution1():
    data = get_raw_input()
    board = read_board(data)

    print("Solution 1")

    fill_board(board)
    print("\n")
    print_board(board)

    return count_printing_time(board)


def solution2():
    data = get_raw_input()
    board = read_board(data)

    print("\n\nSolution 2")

    fill_board(board)
    print("Filled:")
    print_board(board)
    print("\n")

    board = fix_board(board)
    print("\nFixed:")
    print_board(board)
    print("\n")

    fixed = get_raw_input("input2.txt")
    fixed_board = read_board(fixed)
    print("Expected:")
    print_board(fixed_board)
    print("\n")

    return count_printing_time(board)


def main():
    result1 = solution1()
    print(result1)

    result2 = solution2()
    print(result2)


if __name__ == "__main__":
    main()
