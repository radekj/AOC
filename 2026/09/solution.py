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


def solution1():
    data = get_raw_input()
    board = read_board(data)

    fill_board(board)

    print("\n")
    print_board(board)

    return count_printing_time(board)


def solution2():
    data = get_raw_input()
    return 0


def main():
    result1 = solution1()
    print(result1)

    result2 = solution2()
    print(result2)


if __name__ == "__main__":
    main()
