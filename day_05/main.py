from typing import Any, Dict, List, Set, Tuple

FILENAME  = "input.txt"


def get_data(filename: str) -> List[str]:
    with open(filename) as f:
        return f.read().splitlines()



def sol_one(data: List[str]) -> int:
    return 0


def sol_two(data: List[str]) -> int:
    return 0


def main():
    t = sol_one(get_data(FILENAME))
    # t = sol_two(get_data(FILENAME))
    print(t)


if __name__ == "__main__":
    main()
    # output
    # part one: 
    # part two: 
