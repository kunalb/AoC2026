import sys


def matches(ps, bs):
    debug = False
    ps = list(ps)
    i = 0

    debug and print("===", ps)
    for ch in bs:
        debug and print(ch, bs, ps)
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
    l = len(barcode)

    for i in range(1, l + 1):
        test = barcode[:i]
        if matches(test, barcode):
            print(barcode, test, i)
            return i
    
    assert False, barcode


def main():
    codes = [line.strip() for line in sys.stdin]
    print(sum(solve(code) for code in codes))
    print(solve("".join(codes)))


if __name__ == "__main__":
    main()
