import collections
import sys
import itertools


def apply(button, val):
    if button[0] == "/":
        return val // int(button[1:])
    if button[0] == "*":
        return val * int(button[1:])
    if "->" in button:
        a, b = button.split("->")
        return int(str(val).replace(a, b))
    if button == "oct":
        return int(oct(val)[2:])
    if button == "bksp":
        return val // 10
    
    return int(str(val) + button)

def safe_apply(button, val):
    res = apply(button, val)
    if res > 9999:
        return val
    return res

def apply_n(buttons, val):
    res = val
    for button in buttons:
        res = apply(button, res)
    return res

def explore(buttons, val = 0, seen = None):
    seen = seen or set()
    q = collections.deque()
    q.append(0)

    while q:
        val = q.popleft()
        for button in buttons:
            res = safe_apply(button, val)
            if res in seen:
                continue
            seen.add(res)
            q.append(res)

    return sum(seen)


def main():
    buttons = [button[1:-1] for button in sys.stdin.read().strip().split(" ")]
    result = set([0])
    for r in range(1, 4):
        result.update(set(apply_n(bs, 0) for bs in itertools.product(buttons, repeat=r)))
    print(sum(result))
    print(explore(buttons))

if __name__ == "__main__":
    main()
