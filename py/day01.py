import sys
from collections import Counter


def main():
    nums = Counter(int(line) for line in sys.stdin)
    res = nums.most_common()
    print(res[0][0] * res[1][0] * res[2][0])
    print(res[-1][0] * res[-2][0] * res[-3][0])


if __name__ == "__main__":
    main()
