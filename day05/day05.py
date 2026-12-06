def process(a: int, operator: str):
    sa = str(a)

    if operator.startswith("*"):
        operand = int(operator[1:])
        return a * operand
    elif operator.startswith("/"):
        operand = int(operator[1:])
        return a // operand
    elif "->" in operator:
        f, t = operator.split("->")
        return int(str(a).replace(f, t))
    elif operator == "oct":
        return int(oct(a)[2:])
    elif operator == "bksp":
        s = str(a)
        if len(s) <= 1:
            return 0
        else:
            return int(s[:-1])
    else:
        return int(sa + operator)


def parse(line):
    return [item[1:-1] for item in line.split(" ")]


def part1(operators):
    states = {0}

    for i in range(3):
        states = set(process(acc, op) for acc in states for op in operators)

    return sum(states)


print(part1(parse(open("input.txt").read())))


def part2_process(a: int, operator: str):
    r = process(a, operator)
    return r if len(str(r)) <= 4 else a


def part2(operators):
    states = {0}

    while True:
        new_states = set(part2_process(acc, op) for acc in states for op in operators)
        if not new_states.difference(states):
            break
        states.update(new_states)

    return sum(states)


print(part2(parse(open("input.txt").read())))
