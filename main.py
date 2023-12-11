from aoc import get_date, AocClient, FileCreator


def main():
    year, day = get_date()
    client = AocClient()
    data = client.get(year, day)
    creator = FileCreator(year, day, data)
    creator.create_files()


if __name__ == "__main__":
    main()
