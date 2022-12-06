from typing import Any, Dict, List, Set, Tuple

FILENAME  = "input.txt"


def get_data(filename: str) -> List[str]:
    with open(filename) as f:
        return f.read().splitlines()


def _parse_data(data):
    return data[0]


def sol_one(data: List[str]) -> int:
    data = _parse_data(data)
    k = 0
    for i in range(len(data)):
        if len(set(data[i:i+4])) == 4:
            k = i + 4
            break
    return k


def sol_two(data: List[str]) -> int:
    data = _parse_data(data)
    k = 0
    for i in range(len(data)):
        if len(set(data[i:i+14])) == 14:
            k = i + 14
            break
    return k


def main():
    # t = sol_one(get_data(FILENAME))
    t = sol_two(get_data(FILENAME))
    print(t)


if __name__ == "__main__":
    main()
    # output
    # part one: 1896
    # part two: 3452
