from typing import Any, Dict, List, Tuple

FILENAME  = "test_input.txt"


def get_data(filename: str) -> List[str]:
    with open(filename) as f:
        data = f.read().splitlines()
    return [line.split() for line in data]


def sol_one(data):
    return


def sol_two(data):
    return


def main():
    t = sol_one(get_data(FILENAME))
    print(t)


if __name__ == "__main__":
    main()
