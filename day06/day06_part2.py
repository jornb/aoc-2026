from collections import defaultdict, deque
from typing import Any


def bfs(connections: dict[Any, set[Any]], start, end) -> list[Any]:
    if start == end:
        return [start]

    queue = deque([start])
    came_from: dict[Any, Any | None] = {start: None}

    while queue:
        node = queue.popleft()
        for neighbor in connections.get(node, []):
            if neighbor in came_from:
                continue
            came_from[neighbor] = node
            if neighbor == end:
                path = [end]
                while (prev := came_from[path[-1]]) is not None:
                    path.append(prev)
                return path[::-1]
            queue.append(neighbor)

    return []


def parse(line):
    a, bs = line.strip().split("-")
    connections = [(int(a), int(b)) for b in bs.split(",")]
    return list(set([(min(a, b), max(a, b)) for a, b in connections]))


def part2(connections: list[tuple[str, str]]):
    neighbours = defaultdict(set)
    for a, b in connections:
        neighbours[a].add(b)
        neighbours[b].add(a)

    corners = [k for k, v in neighbours.items() if len(v) == 2]

    # Order corners in any valid orientation
    # p0 - p1
    # |    |
    # p2 - p3
    p0 = corners[0]
    p1, p2, p3 = sorted(corners[1:], key=lambda p: len(bfs(neighbours, p0, p)))

    # Make map
    x0s = bfs(neighbours, p0, p1)
    x1s = bfs(neighbours, p2, p3)
    map = []
    for x0, x1 in zip(x0s, x1s):
        map.append(bfs(neighbours, x0, x1))

    def find(map, entry):
        for i, row in enumerate(map):
            if entry in row:
                return i, row.index(entry)
        assert False

    e1 = (47, 30)
    e2 = (29, 59)
    e3 = (56, 35)

    # e1 = (11, 20)
    # e2 = (10, 22)
    # e3 = (12, 20)

    def get_coordinate_of(map, entry):
        i0, j0 = find(map, 1)
        i, j = find(map, entry)
        return i - i0 + e1[0], j - j0 + e1[1]

    def check(map):
        i1 = get_coordinate_of(map, 1)
        i2 = get_coordinate_of(map, 2)
        i3 = get_coordinate_of(map, 3)

        assert i1 == e1

        return i2 == e2 and i3 == e3

    def resample(map, f):
        new_map = [[0 for _ in range(len(map[0]))] for _ in range(len(map))]
        for i0 in range(len(map)):
            for j0 in range(len(map)):
                i1, j1 = f(i0, j0)
                new_map[i0][j0] = map[i1][j1]
        return new_map

    N = len(x0s)
    remaps = [
        lambda i, j: (i, j),
        lambda i, j: (N - 1 - i, j),
        lambda i, j: (i, N - 1 - j),
        lambda i, j: (N - 1 - i, N - 1 - j),
        lambda i, j: (j, i),
        lambda i, j: (N - 1 - j, i),
        lambda i, j: (j, N - 1 - i),
        lambda i, j: (N - 1 - j, N - 1 - i)
    ]
    for f in remaps:
        n = resample(map, f)
        if check(n):
            return get_coordinate_of(n, 2026)


print(",".join(str(x) for x in part2(sum((parse(l) for l in open("input.txt").readlines()), []))))
