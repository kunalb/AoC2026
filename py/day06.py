import sys
from collections import defaultdict, deque
from functools import reduce
from itertools import islice

COORDS = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
TEST_COORDS = {1: (11, 20), 2: (10, 22), 3: (12, 20)}


def distances(pt, grid):
    dgrid = dict()
    dgrid[pt] = 0
    q = deque()

    q.append(pt)
    while q:
        x = q.popleft()
        dist = dgrid[x]
        for y in grid[x]:
            if y in dgrid:
                continue
            dgrid[y] = dist + 1
            q.append(y)

    return dgrid


def allpaths(start, grid):
    q = deque()
    paths = dict()
    paths[start] = []
    q.append(start)

    while q:
        pt = q.popleft()
        path = paths[pt] + [pt]
        for y in grid[pt]:
            if y in paths:
                continue
            paths[y] = path
            q.append(y)

    return paths


def paths(coords, grid, target):
    for x, cs in coords.items():
        paths = allpaths(x, grid)
        print("==", x, cs)
        for y, cs2 in coords.items():
            if y == x:
                continue
            print(y, cs2, paths[y])
        print(target, paths[target])


def print_grid(grid):
    for row in grid:
        for ch in row:
            if ch is not None:
                print(f"{ch:2d} ", end="")
            else:
                print("__ ", end="")
        print()


def index_grid(grid):
    corners = [pt for pt in grid if len(grid[pt]) == 2]
    print(corners)

    top_left = corners[0]
    print(f"{top_left=}")

    tl_paths = allpaths(top_left, grid)
    tl_corner_paths = list((i, len(tl_paths[corners[i]])) for i in range(1, 4))
    print(tl_corner_paths)

    bottom_right = corners[max(tl_corner_paths, key=lambda x: x[1])[0]]
    print(f"{bottom_right=}")

    side = min((x[1] for x in tl_corner_paths))

    top_right, bottom_left = [corners[x[0]] for x in tl_corner_paths if x[1] == side]
    print(f"{top_right=}")
    print(f"{bottom_left=}")

    print(f"{side=}")
    
    grid_ids = [[None] * (side + 1) for _ in range(side + 1)]
    grid_ids[0][0] = top_left
    grid_ids[-1][-1] = bottom_right
    grid_ids[0][-1] = top_right
    grid_ids[-1][0] = bottom_left

    seen = set()
    seen.add(top_left)
    seen.add(top_right)
    idx = 1
    for pt in tl_paths[top_right][1:]:
        grid_ids[0][idx] = pt
        idx += 1
        seen.add(pt)

    for idy in range(1, side + 1):
        for idx in range(0, side + 1):
            above = grid_ids[idy - 1][idx]
            res = set(x for x in grid[above] if x not in seen)
            assert len(res) == 1, res
            grid_ids[idy][idx] = next(iter(res))
            seen.add(grid_ids[idy][idx])

    lookups = dict()
    for i, row in enumerate(grid_ids):
        for j, ch in enumerate(row):
            lookups[ch] = (i, j)

    return lookups


def main():
    mapping = [
        (int(a), list(map(int, b.split(",")))) for (a, b) in
        (line.strip().split("-") for line in sys.stdin.readlines())
    ]

    conns = defaultdict(list)
    for a, bs in mapping:
        conns[a].extend(bs)
        for b in bs:
            conns[b].append(a)

    corners = [pt for pt in conns if len(conns[pt]) == 2]
    corner_dists = [distances(pt, conns) for pt in corners]
    corner_sets = [
            set((a, b) for (a, b) in x.items()) 
            for x in corner_dists
    ]

    center = reduce(lambda x, y: x & y, corner_sets)
    for c in center:
        print(c[0])


    # paths(TEST_COORDS, conns, 7)
    # paths(COORDS, conns, 2026)
    lookups = index_grid(conns)
    for pt, coords in COORDS.items():
        print(pt, coords, lookups[pt])
    print(2026, lookups[2026])



if __name__ == "__main__":
    main()
