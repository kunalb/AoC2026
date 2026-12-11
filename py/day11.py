import sys


def backward(commands):
    ...


def main():
    commands = sys.stdin.readlines()

    acc = 2026
    for command in commands:
        command = command.strip()
        assert command[:len("acc = ")] == "acc = "
        command = command[len("acc = "):]
        if "if" in command:
            work, condition = command.split(" if ")
        else:
            work, condition = command, None

        acc2 = acc
        if condition is None or eval(condition, globals={"acc": acc}):
            acc2 = eval(work)
        # print(acc, command, acc2)
        acc = acc2

    print(acc)
    backward(commands)



if __name__ == "__main__":
    main()

