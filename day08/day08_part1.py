def part1(lines: list[str]):
    seed = lines[0].split()[-1]
    start = int(lines[1].split()[-1])
    length = int(lines[2].split()[-1])

    password = seed

    n = 1
    while len(password) < start + length + 1:
        l = len(password)
        print(f"Step {n}:")
        print(password)
        print(" " * (n - 1) + "^" * n)
        extras = password[n - 1:n - 1 + n][::-1]
        password += extras
        print(password)
        print()
        n += 1

    return password[start - 1:start - 1 + length]


print(part1(open("input.txt").read().splitlines()))
