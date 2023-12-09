import os

from aoc import get_date, create_file, AocClient
from aoc.config import BODY, load_config


def main():
    year, day = get_date()
    client = AocClient()
    data = client.get(year, day)
    cfg = load_config(year, day)
    print(cfg)
    puzzle_path = cfg["puzzle"]
    input_path = cfg["input"]
    readme_path = cfg["readme_path"]
    readme = cfg["puzzle_readme"]
    readme_update = cfg["readme_update"]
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


if __name__ == "__main__":
    main()
