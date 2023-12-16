import webbrowser
from aoc import get_date, AocClient, FileCreator


def main():
    year, day = get_date()
    url = "https://adventofcode.com/{}/day/{}"
    client = AocClient()
    data = client.get(year, day)
    creator = FileCreator(year, day, data)
    creator.create_files()
    webbrowser.open_new_tab(url.format(year, day))


if __name__ == "__main__":
    main()
