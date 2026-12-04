def solve(barcode):
    code = [barcode[0]]
    remaining_barcode = barcode[1:]

    def _check(_code, target):
        for i, b in enumerate(target):
            j = i % len(_code)
            c = _code[j]
            if b == c or b == "?":
                continue
            elif c == "?":
                _code[j] = b
                continue
            else:
                return False, None

        return True, code

    while remaining_barcode:
        ok, new_code = _check(code.copy(), remaining_barcode)
        if ok:
            return len(new_code)

        # Code is invalid, we got to add one more color
        code.append(remaining_barcode[0])
        remaining_barcode = remaining_barcode[1:]

    return len(barcode)


print(sum(solve(s) for s in open("input.txt").read().splitlines()))
print(solve(str().join(open("input.txt").read().splitlines())))
