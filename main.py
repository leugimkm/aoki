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
    README_PATH,
    README_UPDATE,
    PUZZLE_README,
)


def main():
    year, day = get_date()
    client = AocClient()
    data = client.get(year, day)
    puzzle_path = PUZZLE_FILE.format(year, day)
    input_path = INPUT_FILE.format(year, day)
    readme_path = README_PATH.format(year)
    readme = PUZZLE_README.format(year, day)
    readme_update = README_UPDATE.format(year, day, day)
    if not os.path.exists(puzzle_path):
        create_file(puzzle_path, content=BODY)
        print(f"Dir: {puzzle_path} | Created!")
        create_file(input_path, content=data)
        print(f"Downloaded data!")
        create_file(readme_path, readme_update, mode="a")
        print(f"Readme updated!")
        create_file(readme, content="")
    else:
        print(f"Dir: {puzzle_path} | Already exists!")
    print(puzzle_path)
    print(input_path)


if __name__ == "__main__":
    main()
