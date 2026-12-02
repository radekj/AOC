from __future__ import annotations


def read_input(filename):
    with open(filename) as f:
        return f.read()


def count_tail(tail, next_head, i):
    x, y = tail
    hx, hy = next_head
    new_x, new_y = x, y

    xdiff = hx - x
    ydiff = hy - y

    # if next_head == (5, 1):
        # import pdb;pdb.set_trace()


    tail = list(tail)
    head = list(next_head)
    if all([tail[i] - 1 <= head[i] <= tail[i] + 1 for i in range(2)]):
        return tail
    (tail_x, tail_y), (head_x, head_y) = tail, head
    if tail_x == head_x:
        tail[1] += int(tail_y < head_y) * 2 - 1
    elif tail_y == head_y:
        tail[0] += int(tail_x < head_x) * 2 - 1
    else:
        tail[0] += int(tail_x < head_x) * 2 - 1
        tail[1] += int(tail_y < head_y) * 2 - 1
    return tail



    if abs(xdiff) > 1:
        new_x = x + xdiff // 2
        new_y = y + ydiff

    if abs(ydiff) > 1:
        new_y = y + ydiff // 2
        new_x = x + xdiff

    return (new_x, new_y)


def move(head, tail, direction, i):
    head_x, head_y = head

    if direction == "R":
        head = (head_x + 1, head_y)

    if direction == "L":
        head = (head_x - 1, head_y)

    if direction == "U":
        head = (head_x, head_y + 1)

    if direction == "D":
        head = (head_x, head_y - 1)

    tail = count_tail(tail, head, i)

    return head, tail


def calculate(data):
    nodes_count = 2
    nodes = [(0,0) for i in range(nodes_count)]
    visited = []

    for movement in data.splitlines():
        step_direction, times = movement.split()
        times = int(times)

        for i in range(times):
            for i in range(nodes_count - 1):
                next_head, next_following = move(nodes[i], nodes[i+1], step_direction, i)
                nodes[i], nodes[i+1] = next_head, next_following

            tail = nodes[-1]
            if tail not in visited:
                visited.append(tail)

    result = len(visited)
    return result


def calculate2(data):
    nodes_count = 10
    nodes = [(0,0) for i in range(nodes_count)]
    visited = []

    for movement in data.splitlines():
        step_direction, times = movement.split()
        times = int(times)

        # print()
        # print("HEAD:", nodes[0])
        # print("TAIL:", nodes[-1])

        for i in range(times):

            for i in range(nodes_count - 1):
                # print(i, nodes_count)
                next_direction = step_direction if i == 0 else "0"
                next_head, next_following = move(nodes[i], nodes[i+1], next_direction, i)
                nodes[i], nodes[i+1] = next_head, next_following

            # print("NODES:", nodes)
            # for i in range(15, -15, -1):
            #     for j in range(0, 15, 1):
            #         if (j, i) in nodes:
            #             print(nodes.index((j,i)), end="")
            #         elif (j,i) in visited:
            #             print("#", end="")
            #         else:
            #             print(".", end="")
            #     print()
            # print()
            # import pdb;pdb.set_trace()


            tail = nodes[-1]
            if tail not in visited:
                visited.append(tail)

    result = len(visited)
    return result



def main():
    input_data = read_input("input.txt")
    result = calculate(input_data)
    print("RESULT:", result)
    result2 = calculate2(input_data)
    print("RESULT2:", result2)


if __name__ == "__main__":
    main()
