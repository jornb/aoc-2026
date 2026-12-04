def part1(rows):
    H = len(rows)
    W = len(rows[0])
    result = 0

    for r0 in range(H):
        for c0 in range(W):
            if rows[r0][c0] != "#":
                continue

            max_size = min(H - r0, W - c0)
            for s in range(1, max_size):
                if rows[r0 + s][c0] == "#" and rows[r0][c0 + s] == "#" and rows[r0 + s][c0 + s] == "#":
                    result += 1

    return result


print(part1(open("input.txt").read().splitlines()))


def part2(rows):
    S = len(rows)
    result = 0

    def is_inside(r, c):
        return 0 <= r < S and 0 <= c < S

    for r0 in range(S):
        for c0 in range(S):
            if rows[r0][c0] != "#":
                continue

            for dr in range(1, S):
                for dc in range(0, S):
                    p1 = (r0 + dr, c0 + dc)
                    p2 = (r0 + dc, c0 - dr)
                    p3 = (r0 + dr + dc, c0 + dc - dr)

                    if all(is_inside(r, c) and rows[r][c] == "#" for r, c in [p1, p2, p3]):
                        result += 1

    return result


print(part2(open("input.txt").read().splitlines()))
