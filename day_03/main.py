from string import ascii_lowercase, ascii_uppercase
from typing import Any, Dict, List, Tuple

FILENAME  = "input.txt"

p1 = {k: v for k, v in zip(ascii_lowercase, range(1, 27))}
p2 = {k: v for k, v in zip(ascii_uppercase, range(27, 53))}
HF = lambda c: ord(c) - 96 if c.islower() else ord(c) - 38


def get_data(filename: str) -> List[str]:
    with open(filename) as f:
        return f.read().splitlines()


def sol_one(data):
    t = []
    k = 0
    for s in data:
        len_ = len(s)
        a = s[:len_//2]
        b = s[len_//2:]
        t.append(*list(set(a) & set(b)))
    for c in t:
        if c.islower():
            k += p1[c]
        else:
            k += p2[c]
    return k


def sol_two(data):
    t = []
    k = 0
    for i in range(0, len(data), 3):
        a, b, c = data[i: i+3]
        t.append(*list(set(a) & set(b) & set(c)))
    for x in t:
        if x.islower():
            k += p1[x]
        else:
            k += p2[x]
    return k


def sol_one_alt(data) -> int:
    return sum(
        HF(*set(s[:len(s)//2]).intersection(s[len(s)//2:])) 
        for s in data
    )


def sol_two_alt(data) -> int:
    return sum(
        HF(*set(data[i:i+3][0]).intersection(*data[i:i+3][1:]))
        for i in range(0, len(data), 3)
    )


def main():
    t = sol_two_alt(get_data(FILENAME))
    print(t)


if __name__ == "__main__":
    main()
    # output
    # part one: 7872
    # part two: 2497
