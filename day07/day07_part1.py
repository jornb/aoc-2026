def part1(lines: list[str]):
    statements = {}
    for line in lines:
        node, fact = line.split(maxsplit=1)
        statements[node] = fact

    knowns = {}
    for node, fact in statements.items():
        if fact.startswith("is at "):
            x, y = fact.split(" ")[2].split(",")
            knowns[node] = (int(x), int(y))

    while "SHOVEL" not in knowns:
        unknowns = set(statements.keys()) - set(knowns.keys())
        for node in unknowns:
            fact = statements[node]
            if fact.startswith("is between "):
                split = fact.split()
                a, b = split[2], split[4]
                if a in knowns and b in knowns:
                    x0, y0 = knowns[a]
                    x1, y1 = knowns[b]
                    knowns[node] = (x0 + x1) // 2, (y0 + y1) // 2
            elif "from" in fact:
                split = fact.split()
                dx, dy = split[1].split(",")
                frm = split[3]
                if frm in knowns:
                    x0, y0 = knowns[frm]
                    knowns[node] = x0 + int(dx), y0 + int(dy)
            else:
                assert False

    x, y = knowns["SHOVEL"]
    return f"{x},{y}"


print(part1(open("input.txt").read().splitlines()))
