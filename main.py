import os

from aoc import get_day, get_year, create_file


def main():
    year = get_year()
    day = get_day()
    filename = f"puzzles/{year}/day_{day:02}.py"
    if not os.path.exists(filename):
        create_file(filename)


if __name__ == "__main__":
    main()






