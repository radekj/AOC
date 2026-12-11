TREE = "#"


def get_raw_input(filename="input.txt"):
    with open(filename, "r") as f:
        return f.read().strip().split()


def solution1():
    map_ = get_raw_input()
    squares = 0

    for row_index, row in enumerate(map_):
        for index, point in enumerate(row):
            if point is TREE:
                dist = 0

                for next_point in row[index + 1 :]:
                    dist += 1

                    try:
                        third_corner = map_[row_index + dist][index]
                        fourth_corner = map_[row_index + dist][index + dist]
                    except IndexError:
                        continue

                    if (
                        next_point is TREE
                        and third_corner is TREE
                        and fourth_corner is TREE
                    ):
                        squares += 1

    return squares


def solution2():
    map_ = get_raw_input()
    squares = []
    trees_coords = []

    for row_index, row in enumerate(map_):
        for index, point in enumerate(row):
            if point is TREE:
                trees_coords.append((row_index, index))

    for index, tree in enumerate(trees_coords):
        for next_tree in trees_coords[index + 1 :]:
            dist_x = abs(next_tree[0] - tree[0])
            dist_y = abs(next_tree[1] - tree[1])

            # third corner
            if next_tree[1] > tree[1]:
                third_corner_x = next_tree[0] + dist_y
                third_corner_y = next_tree[1] - dist_x
            else:
                third_corner_x = next_tree[0] + dist_y
                third_corner_y = next_tree[1] + dist_x
            third_corner = (third_corner_x, third_corner_y)

            # fourth_corner
            if next_tree[1] > tree[1]:
                fourth_corner_x = tree[0] + dist_y
                fourth_corner_y = tree[1] - dist_x
            else:
                fourth_corner_x = tree[0] + dist_y
                fourth_corner_y = tree[1] + dist_x
            fourth_corner = (fourth_corner_x, fourth_corner_y)

            if (
                tree in trees_coords
                and next_tree in trees_coords
                and third_corner in trees_coords
                and fourth_corner in trees_coords
            ):
                square = sorted((tree, next_tree, third_corner, fourth_corner))

                if square not in squares:
                    squares.append(square)

    return len(squares)


def main():
    result1 = solution1()
    print(result1)

    result2 = solution2()
    print(result2)


if __name__ == "__main__":
    main()
