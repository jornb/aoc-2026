comptime waypoints = "roygbv"
comptime N = 6


def index_of(w: String) raises -> Int:
    var i = String(waypoints).find(w)
    if i < 0:
        raise Error("unknown waypoint: " + w)
    return i


def distance(start: String, end: String) raises -> Int:
    if start == end:
        return N

    var i0 = index_of(start)
    var i1 = index_of(end)
    if i1 > i0:
        return i1 - i0
    else:
        return N - i0 + i1


def part1(program: String) raises -> Int:
    var sum = 0
    var cur = String(waypoints[byte=0])
    for w in program.codepoint_slices():
        sum += distance(cur, String(w))
        cur = String(w)
    return sum


def part2(program: String) raises -> Int:
    var counts = List[Int](length=N, fill=0)
    var remaining = 0
    for w in program.codepoint_slices():
        counts[index_of(String(w))] += 1
        remaining += 1

    var sum = 0
    var cur = String(waypoints[byte=0])
    while remaining > 0:
        var nxt = String("")
        var best = -1
        for i in range(N):
            if counts[i] > 0:
                var w = String(waypoints[byte=i])
                var d = distance(cur, w)
                if d > best:
                    best = d
                    nxt = w
        sum += best
        counts[index_of(nxt)] -= 1
        remaining -= 1
        cur = nxt

    return sum


def check(cond: Bool, msg: String) raises:
    if not cond:
        raise Error("assertion failed: " + msg)


def read_input() raises -> String:
    with open("input.txt", "r") as f:
        return String(f.read().strip())


def main() raises:
    check(part1("obbvb") == 16, "part1('obbvb') == 16")
    print(part1(read_input()))

    check(part2("vrvbvg") == 33, "part2('vrvbvg') == 33")
    check(part2("groovyyoyo") == 55, "part2('groovyyoyo') == 55")
    check(part2("roygbvroygbvroygbv") == 103, "part2('roygbvroygbvroygbv') == 103")
    print(part2(read_input()))
