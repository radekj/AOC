from collections import defaultdict, deque


def get_raw_input(filename="input.txt"):
    with open(filename, "r") as f:
        return f.read().split()


def read_graph(data):
    graph = defaultdict(list)
    for row in data:
        node, connections = row.split("-")
        connections = [int(i) for i in connections.split(",")]
        graph[int(node)].extend(connections)
        for other_node in connections:
            graph[other_node].append(int(node))
    return graph


def get_corners(graph):
    return [i for i in graph if len(graph[i]) == 2]


def clear_connections(graph, ring):
    for old_node in ring:
        for node in graph:
            if old_node in graph[node]:
                graph[node].remove(old_node)
    return graph


def remove_ring(graph, corner):
    corner_connections = graph[corner]
    next_node = corner_connections[0]
    graph[next_node].remove(corner)
    ring = []

    while next_node != corner:
        new_next_node = 0

        for neighbour in graph[next_node]:
            if len(graph[neighbour]) < 4:
                new_next_node = neighbour
                graph[neighbour].remove(next_node)

        ring.append(next_node)
        graph.pop(next_node)

        next_node = new_next_node

    ring.append(corner)
    graph.pop(corner)

    graph = clear_connections(graph, ring)

    return graph, ring


def get_coords_for_nodes_in_ring(ring, ring_corners, node_a, node_b):
    right, up, left, down = (1, 0), (0, 1), (-1, 0), (0, -1)
    dq = deque([right, up, left, down])
    start_corner = ring.pop(-1)

    x, y = 0, 0
    coords = {start_corner: (x, y)}

    for point in ring:
        step = dq[0]
        x += step[0]
        y += step[1]

        if point in ring_corners:
            dq.rotate(-1)

        coords[point] = (x, y)

    coords_a = coords[node_a]
    coords_b = coords[node_b]

    vector = (coords_a[0] - coords_b[0], coords_a[1] - coords_b[1])

    return vector


def solution1():
    graph = read_graph(get_raw_input("input.txt"))

    while len(graph) > 1:
        corners = get_corners(graph)
        graph, _ = remove_ring(graph, corners[0])

    return graph.popitem()[0]


def solution2():
    """
    all rings: 20
    1: ring 15
    2: ring 12
    3: ring 15
    2026: ring 12

    The light with ID 1 goes at coordinates 47,30.
    The light with ID 2 goes at coordinates 29,59.
    The light with ID 3 goes at coordinates 56,35.
    """
    graph = read_graph(get_raw_input("input.txt"))
    rings = defaultdict(list)
    ring_corners = defaultdict(list)
    ring_num = 20

    while len(graph) > 1:
        ring_num -= 1
        corners = get_corners(graph)
        graph, ring = remove_ring(graph, corners[0])
        rings[ring_num].extend(ring)
        ring_corners[ring_num].extend(corners)

    # points 1 and 3
    ring_num = 15
    ring = rings[ring_num]
    corners = ring_corners[ring_num]

    x, y = get_coords_for_nodes_in_ring(ring, corners, 1, 3)
    point_1 = (47, 30)
    point_3 = point_1[0] - y, point_1[1] - x
    print("point 1:", point_1)
    print("point 3:", point_3)

    # points 2 and 2026
    ring_num = 12
    ring = rings[ring_num]
    corners = ring_corners[ring_num]

    x, y = get_coords_for_nodes_in_ring(ring, corners, 2, 2026)
    point_2 = (29, 59)
    point_2026 = point_2[0] - x, point_2[1] + y
    print("point 2:", point_2)
    print("point 2026:", point_2026)


def main():
    result1 = solution1()
    print(result1)

    solution2()


if __name__ == "__main__":
    main()
