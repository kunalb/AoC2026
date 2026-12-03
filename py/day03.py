import sys
from itertools import combinations


def solve(grid, rotated=False):
    treelist = list()
    for i, row in enumerate(grid):
        for j, pt in enumerate(row):
            if pt != "#":
                continue
            tree = i + (j * 1j)
            treelist.append(tree)
                
    treeset = set(treelist)

    count = 0
    for (a, b) in combinations(treelist, 2):
        if not rotated and a.real != b.real:
            continue

        if not (a.real <= b.real and a.imag < b.imag):
            continue

        vec = b - a
        pt = b
        result = True
        for _ in range(2):
            vec *= -1j
            pt += vec
            result &= pt in treeset

        if result:
            count += 1

    print(count)


def main():
    grid = sys.stdin.read().strip().split()
    solve(grid)
    solve(grid, rotated=True)


if __name__ == "__main__":
    main()
