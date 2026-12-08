import sys
import math


def walk_backwards(seed, x):
    seed_len = len(seed)
    if x < seed_len:
        return seed[x]

    offset = x - seed_len + 1
    guess = int(math.sqrt(offset * 2)) + 1
    while (result := (guess * guess + guess - (offset * 2))) > 0:
        guess -= 1

    if result == 0:
        step = guess
    else:
        step = guess + 1

    step_offset = offset - (step * (step - 1))//2 
    return walk_backwards(seed, 2 * step - step_offset -1)


def main():
    seed, start, length = map(lambda x: x.strip().split(": ")[1], sys.stdin.readlines())
    start = int(start)
    length = int(length)

    for i in range(start - 1, start - 1 + length):
        print(walk_backwards(seed, i), end="")
    print()
     
    start += 100000000000000
    for i in range(start - 1, start - 1 + length):
        print(walk_backwards(seed, i), end="")
    print()

    

if __name__ == "__main__":
    main()
