import sys
from itertools import combinations


def part1(grid):
    crosses = []
    for i, row in enumerate(grid):
        crosses.append(dict())
        for j, pt in enumerate(row):
            if pt == "#":
                crosses[i][j] = True

    squares = 0
    for i, row in enumerate(crosses):
        for (a, b) in combinations(list(row.keys()), 2):
            side = b - a
            if (i + side) >= len(crosses):
                continue

            bottom = crosses[i + side]
            if a in bottom and b in bottom:
                squares +=1 

    print(squares)


def part2(grid):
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
    part1(grid)
    part2(grid)


if __name__ == "__main__":
    main()
