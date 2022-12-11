from utils import get_data, get_modules


def main():
    year, days = "2022", 11
    modules = get_modules(year, days)
    for i, module in enumerate(modules, 1):
        data = get_data(f"{year}/inputs/{i:02}.in")
        print(f"--- AOC {year} ... Day {i:02} ---")
        print("Part one:", module.part_one(data))
        print("Part two:", module.part_two(data))


if __name__ == "__main__":
    main()
