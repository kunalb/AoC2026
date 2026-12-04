import sys


def matches(ps, bs):
    ps = list(ps)
    i = 0

    for ch in bs:
        if ps[i] == "?" and ch == "?":
            ...
        elif ps[i] == "?":
            ps[i] = ch
        elif ch == "?":
            ...
        elif ps[i] != ch:
            return False
        
        i = (i + 1) % len(ps)

    return True


def solve(barcode):
    for i in range(1, len(barcode) + 1):
        test = barcode[:i]
        if matches(test, barcode):
            return i
    
    assert False, barcode


def main():
    codes = [line.strip() for line in sys.stdin]
    print(sum(solve(code) for code in codes))
    print(solve("".join(codes)))


if __name__ == "__main__":
    main()
