from typing import List, Set, Tuple

FILENAME  = "input.txt"


def get_data(filename: str) -> List[str]:
    with open(filename) as f:
        return f.read().splitlines()


def _f(s: str) -> Tuple[int, int]:
    return tuple(map(int, s.split("-")))


def _g(a: int, b: int) -> Set[int]:
    return set(range(a, b+1))


def _h(s: str) -> Tuple[Set[int], Set[int]]:
    a, b = s.split(",")
    return _g(*_f(a)), _g(*_f(b))


def sol_one(data: List[str]) -> int:
    k = 0
    for line in data:
        x, y = _h(line)
        if x.issubset(y) or x.issuperset(y):
            k += 1
    return k


def sol_two(data: List[str]) -> int:
    k = 0
    for line in data:
        x, y = _h(line)
        if x.intersection(y):
            k += 1
    return k


def main():
    # t = sol_one(get_data(FILENAME))
    t = sol_two(get_data(FILENAME))
    print(t)


if __name__ == "__main__":
    main()
    # output
    # part one: 599
    # part two: 928
