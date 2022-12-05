from typing import Any, Dict, List, Set, Tuple

FILENAME  = "input.txt"


def get_data(filename: str) -> List[str]:
    with open(filename) as f:
        return f.read().splitlines()


def _parse_data(data):
    sep = data.index("") - 1
    crates = list(map(list, zip(*reversed(
        [list(x[1::4]) for x in data[:sep]]
    ))))
    commands = [
        list(map(int, x.split()[1::2]))
        for x in data[sep+2:]
    ]
    t = [[x for x in row if x != " "] for row in crates]
    return t, commands


def sol_one(data: List[str]) -> int:
    t, c = _parse_data(data)
    for x, y, z in c:
        for _ in range(x):
            t[z-1].append(t[y-1].pop())
    return "".join(x[-1] for x in t)


def sol_two(data: List[str]) -> int:
    t, c = _parse_data(data)
    for x, y, z in c:
        if x == 1:
            t[z-1].append(t[y-1].pop())
        else:
            tmp = [t[y-1].pop() for _ in range(x)]
            for e in tmp[::-1]:
                t[z-1].append(e)
    return "".join(x[-1] for x in t)


def main():
    # t = sol_one(get_data(FILENAME))
    t = sol_two(get_data(FILENAME))
    print(t)


if __name__ == "__main__":
    main()
    # output
    # part one: WCZTHTMPS
    # part two: BLSGJSDTS
