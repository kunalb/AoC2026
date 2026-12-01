import sys
from collections import Counter
from functools import reduce
from operator import mul


def main():
    nums = Counter(int(line) for line in sys.stdin)
    res = [k for (k, v) in nums.most_common()]
    print(reduce(mul, res[:3], initial=1))
    print(reduce(mul, res[-3:], initial=1))


if __name__ == "__main__":
    main()
