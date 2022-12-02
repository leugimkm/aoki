from typing import List

FILENAME = "input.txt"


def get_data(filename: str) -> List[str]:
    with open(filename) as f:
        return f.read().splitlines()


def sol(data: List[str]) -> List[int]:
    t, s = [], 0
    for x in data:
        if x:
            s += int(x)
        else:
            t.append(s)
            s = 0
    t.append(s)
    return t


def alt_sol():
    t = [
        sum(int(n) for n in lines.splitlines())
        for lines in "".join(open(FILENAME)).split("\n\n")
    ]
    print(max(t))
    print(sum(sorted(t)[-3:]))


def main():
    t = sol(get_data(FILENAME))
    print(max(t))
    print(sum(sorted(t)[-3:]))


if __name__ == "__main__":
    main()
    # alt_sol()
    # output:
    # 70764
    # 203905
