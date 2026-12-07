from collections import defaultdict


def parse(line):
    a, bs = line.strip().split("-")
    connections = [(int(a), int(b)) for b in bs.split(",")]
    return list(set([(min(a, b), max(a, b)) for a, b in connections]))


def part1(connections: list[tuple[str, str]]):
    neighbours = defaultdict(set)
    for a, b in connections:
        neighbours[a].add(b)
        neighbours[b].add(a)

    corners = [k for k, v in neighbours.items() if len(v) == 2]

    heads = [(k, [k]) for k in corners]
    shortest_path = {k: 1 for k in corners}
    while heads:
        k, path = heads.pop(0)
        for n in neighbours[k]:
            if n in path:
                continue

            if n not in shortest_path or shortest_path[n] > len(path) + 1:
                shortest_path[n] = len(path) + 1
                heads.append((n, path + [n]))

    k, v = max(shortest_path.items(), key=lambda kv: kv[1])
    return k


print(part1(sum((parse(l) for l in open("input.txt").readlines()), [])))
