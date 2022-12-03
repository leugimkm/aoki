from typing import List

FILENAME  = "input.txt"

T = {"A": 0, "B": 1, "C": 2}
P = {"X": 0, "Y": 1, "Z": 2}
SG = {"A": "Y", "B": "Z", "C": "X"}
SP = {"A": "Z", "B": "X", "C": "Y"}
SE = {"A": "X", "B": "Y", "C": "Z"}


def get_data(filename: str) -> List[str]:
    with open(filename) as f:
        data = f.read().splitlines()
    return [line.split() for line in data]


def sol_one(data):
    s = k = 0
    for e, p in data:
        k += P[p] + 1
        if T[e] - P[p] == 0:
            s += 3
        elif T[e] - P[p] in (1, -2):
            s += 0
        else:
            s += 6
    t = s + k
    return t


def sol_one_alt(data):
    s = 0
    a, b = "ABC", "XYZ"
    for e, p in data:
        i = a.index(e)
        j = b.index(p)
        s += {0: 3, 1: 6, 2: 0}[(j - i) % 3] + (j + 1)
    return s


def sol_two(data):
    s = k = t = 0
    for e, p in data:
        if p == "Z":
            s += 6
            t = P[SG[e]]
        if p == "X":
            s += 0
            t = P[SP[e]]
        if p == "Y":
            s += 3
            t = P[SE[e]]
        k += t + 1
    t = s + k
    return t


def main():
    t = sol_one(get_data(FILENAME))
    print(t)


if __name__ == "__main__":
    main()
    # part one: 13221
    # part two: 13131
