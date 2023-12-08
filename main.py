import os

from aoc import (
    get_date,
    create_file, 
    create_file, 
    AocClient, 
)
from aoc.config import (
    INPUT_FILE,
    PUZZLE_FILE,
    BODY, 
)


def main():
    year, day = get_date()
    client = AocClient()
    data = client.get(year, day)
    puzzle_path = PUZZLE_FILE.format(year, day)
    input_path = INPUT_FILE.format(year, day)
    if not os.path.exists(puzzle_path):
        create_file(puzzle_path, content=BODY)
        print(f"Dir: {puzzle_path} | Created!")
        create_file(input_path, content=data)
        print(f"Downloaded data!")
    else:
        print(f"Dir: {puzzle_path} | Already exists!")
    print(puzzle_path)
    print(input_path)


if __name__ == "__main__":
    main()
