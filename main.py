import webbrowser

from aoc import AocClient, FileCreator, get_date

URL = "https://adventofcode.com/{}/day/{}"


def main():
    year, day = get_date()
    client = AocClient()
    data = client.get(year, day)
    creator = FileCreator(str(year), str(day), str(data))
    creator.create_files()
    webbrowser.open_new_tab(URL.format(year, day))


if __name__ == "__main__":
    main()
