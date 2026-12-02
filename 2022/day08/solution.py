from __future__ import annotations

import  numpy as np

def read_input(filename):
    with open(filename) as f:
        return f.read()


def calculate(data):
    matrix = []
    for line in data.splitlines():
        matrix.append([int(l) for l in line])

    visible = []
    size_x = len(matrix[0])
    size_y = len(matrix)

    for x in range(size_x):
        temp = -1
        for y in range(size_y):
            height = matrix[x][y]
            if height >= temp:
                if height > temp:
                    if (x, y) not in visible:
                        visible.append((x, y))
                temp = height


    for y in range(size_y):
        temp = -1
        for x in range(size_x):
            height = matrix[x][y]
            if height >= temp:
                if height > temp:
                    temp = height
                    if (x, y) not in visible:
                        visible.append((x, y))


    for x in range(size_x):
        temp = -1
        for y in range(size_y - 1, -1, -1):
            height = matrix[x][y]
            if height >= temp:
                if height > temp:
                    temp = height
                    if (x, y) not in visible:
                        visible.append((x, y))


    for y in range(size_y - 1, -1, -1):
        temp = -1
        for x in range(size_x - 1, -1, -1):
            height = matrix[x][y]
            if height >= temp:
                if height > temp:
                    temp = height
                    if (x, y) not in visible:
                        visible.append((x, y))

    result = len(visible)
    return result


def calculate2(data):
    trees = 0

    matrix = []
    for line in data.splitlines():
        matrix.append([int(l) for l in line])

    scores = []
    size_x = len(matrix[0])
    size_y = len(matrix)

    for x in range(size_x):
        if x == 0 or x == size_x - 1:
            continue

        for y in range(size_y):
            if y == 0 or y == size_y - 1:
                continue

            height = matrix[x][y]

            left = 0
            next_y = y
            next_height = -1
            while height > next_height:
                next_y -= 1
                if next_y > size_y - 1 or next_y < 0:
                    break
                next_height = matrix[x][next_y]
                left += 1

            right = 0
            next_y = y
            next_height = -1
            while height > next_height:
                next_y += 1
                if next_y > size_y - 1 or next_y < 0:
                    break
                next_height = matrix[x][next_y]
                right += 1

            ups = 0
            next_x = x
            next_height = -1
            while height > next_height:
                next_x -= 1
                if next_x > size_x - 1 or next_x < 0:
                    break
                next_height = matrix[next_x][y]
                ups += 1

            downs = 0
            next_x = x
            next_height = -1
            while height > next_height:
                next_x += 1
                if next_x > size_x - 1 or next_x < 0:
                    break
                next_height = matrix[next_x][y]
                downs += 1

            score = left * right * ups * downs
            scores.append(score)

    result = max(scores)
    return result


def main():
    input_data = read_input("input.txt")
    result = calculate(input_data)
    result2 = calculate2(input_data)
    print("RESULT:", result)
    print("RESULT2:", result2)


if __name__ == "__main__":
    main()
