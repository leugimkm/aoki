from typing import Dict, List

FILENAME  = "input.txt"


def get_data(filename: str) -> List[str]:
    with open(filename) as f:
        return f.read().splitlines()


def _parse_data(data) -> Dict[str, int]:
    pwd, d = [], {}
    for line in data:
        if line.startswith("$ cd"):
            _, _, dir_, = line.split()
            if ".." not in dir_:
                pwd.append(dir_)
                d["/".join(pwd)] = 0
            else:
                pwd.pop()
        elif line.startswith("$") or line.startswith("dir"):
            continue
        else:
            s, _ = line.split()
            for i, dir_ in enumerate(pwd):
                d["/".join(pwd[:i+1])] += int(s)
    return d


def sol_one(data: List[str]) -> int:
    data = _parse_data(data)
    return sum(x for x in data.values() if x <= 100_000)


def sol_two(data: List[str]) -> int:
    data = _parse_data(data)
    total = data["/"]
    REQUIRED = 70_000_000 - 30_000_000
    t = []
    for s in data.values():
        if total - s < REQUIRED:
            t.append(s)
    return min(t)


def main():
    # t = sol_one(get_data(FILENAME))
    t = sol_two(get_data(FILENAME))
    print(t)


if __name__ == "__main__":
    main()
    # output
    # part one: 1611443
    # part two: 2086088
