import sys

from collections import Counter


paths = "roygbv"
lookup = {c: idx for (idx, c) in enumerate(paths)}


def main():
    path = sys.stdin.read().strip()
    dist = 0
    pt = "r"

    for ch in path:
        newdist = lookup[ch] - lookup[pt]
        if newdist <= 0:
            newdist += 6
        dist += newdist
        pt = ch
    print(dist)

    counter = Counter(path)
    print(counter)

    max_dist = 0
    max_dist += 6 * counter["r"]
    cur = "r"
    for ch in "vbgyo":
        if ch not in counter:
            continue
        step = (lookup[ch] - lookup[cur]) % 6
        max_dist += step + 6 * (counter[ch] - 1)
        cur = ch
    print(max_dist)


if __name__ == "__main__":
    main()
