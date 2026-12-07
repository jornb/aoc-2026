import sympy as sp


def extract_nodes(line: str):
    node, fact = line.split(maxsplit=1)
    split = fact.split()
    if "is between" in fact:
        return [node, split[2], split[4]]
    elif "from" in fact:
        return [node, split[3]]
    else:
        return [node]


def part2(lines: list[str]):
    vars = {}
    all_vars = []
    for line in lines:
        for node in extract_nodes(line):
            if node not in vars:
                x = sp.symbols(f"{node}_x")
                y = sp.symbols(f"{node}_y")
                vars[node] = (x, y)
                all_vars += [x, y]

    equations = []
    for line in lines:
        node, fact = line.split(maxsplit=1)

        if fact.startswith("is at "):
            x, y = fact.split(" ")[2].split(",")
            nx, ny = vars[node]
            equations.append(sp.Eq(nx, int(x)))
            equations.append(sp.Eq(ny, int(y)))
        elif fact.startswith("is between "):
            split = fact.split()
            a, b = split[2], split[4]
            ax, ay = vars[a]
            bx, by = vars[b]
            nx, ny = vars[node]
            equations.append(sp.Eq(nx, (ax + bx) / 2))
            equations.append(sp.Eq(ny, (ay + by) / 2))
        elif "from" in fact:
            split = fact.split()
            dx, dy = split[1].split(",")
            dx, dy = int(dx), int(dy)
            n0 = split[3]
            x0, y0 = vars[n0]
            nx, ny = vars[node]
            equations.append(sp.Eq(nx, x0 + dx))
            equations.append(sp.Eq(ny, y0 + dy))

    nx, ny = vars["X"]

    result = sp.linsolve(equations, all_vars)
    result = dict(zip(all_vars, next(iter(result))))

    x = result[nx]
    y = result[ny]
    return f"{x},{y}"


print(part2(open("input.txt").read().splitlines()))
