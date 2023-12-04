import os

from aoc import get_date, create_file


def main():
    year, day = get_date()
    filename = f"puzzles/{year}/day_{day:02}.py"
    if not os.path.exists(filename):
        create_file(filename)
        print(f"Dir: {filename} | Created!")
    else:
        print(f"Dir: {filename} | Already exists!")


if __name__ == "__main__":
    main()
