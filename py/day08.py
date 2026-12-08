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

    # print(x, "Step", step, "offset", offset, step_offset, "origin", 2 * step - step_offset - 1)

    return walk_backwards(seed, 2 * step - step_offset -1)


    


def main():
    seed = "thbdfwsv"
    start = 1458  + 100000000000000
    length = 16

    # seed = "abcde"
    # start = 60 + 100000000000000
    # length = 8

    # cur = seed
    # for i in range(0, start + length):
    #     cur = cur + cur[i:i + i + 1][::-1]

    # print(cur[start-1: start -1 + length])

    for i in range(start - 1, start - 1 + length):
        print(walk_backwards(seed, i), end="")

    # for i in range(100000000000000 + start -1, 100000000000000 + start -1 + length):
    #    walk_backwards(seed, i)

    

if __name__ == "__main__":
    main()
