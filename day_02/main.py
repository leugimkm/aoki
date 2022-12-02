from typing import List

FILENAME  = "input.txt"


def get_data(filename: str) -> List[str]:
    with open(filename) as f:
        data = f.read().splitlines()
    return data


def sol(data):
    return 0


def main():
    pass


if __name__ == "__main__":
    main()
