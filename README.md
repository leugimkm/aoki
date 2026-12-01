![maintenance](https://img.shields.io/maintenance/yes/2026)

                 __                 __           ____                  __
      ____ _____/ /   _____  ____  / /_   ____  / __/  _________  ____/ /__
     / __ `/ __  / | / / _ \/ __ \/ __/  / __ \/ /_   / ___/ __ \/ __  / _ \
    / /_/ / /_/ /| |/ /  __/ / / / /_   / /_/ / __/  / /__/ /_/ / /_/ /  __/
    \__,_/\__,_/ |___/\___/_/ /_/\__/   \____/_/     \___/\____/\__,_/\___/

# Advent of Code

Solutions for _Advent of Code_ programming puzzles that can be found at
[adventofcode.com](https://adventofcode.com)

## About Advent of Code

_Advent of Code_ is an annual event created by Eric Wastl. From December 1st to 25th,
a new programming puzzle is released every day.

The challenges cover a variety of topics, including algorithms, data structures,
mathematics, problem-solving, and programming concepts.

## Getting Started

### Requirements

Before getting started, make sure you have:

- Python installed (compatible with the version specified in `pyproject.toml`).
- **uv** installed.
- An **Advent of Code** account

### Clone the repository

```sh
git clone https://github.com/leugimkm/advent_of_code.git
cd advent_of_code
```

### Install dependencies

Install and synchronize the project dependencies:

```sh
uv sync
```

### Configure your session cookie

To download your personalized puzzles inputs, you need to configure your
_Advent of Code_ session cookie:

- Log in to **Advent of Code**.
- Open your browser's Developer Tools.
- Navigate to the **Application** (or **Storage**) tab.
- Find **Cookies** and select `https://adventofcode.com`.
- Copy the value of the session cookie.

Create a `.env` file in the repository root:

```sh
AOC_COOKIE="...your session cookie"
```

> [!IMPORTANT]
> Keep your session cookie private. Do not commit your `.env` file or share your cookie with anyone.

## Usage

### Initialize a puzzle

Run the main script to initialize the project:

```sh
uv run main.py
```

> [!NOTE]
> The initialization process automatically: creates the necessary directories
> for each puzzle, downloads your personalized puzzle input, generates an
> individual README for the puzzle, and updates the corresponding yearly README.
>
> Existing puzzle directories are not overwritten.

### Run solutions

### Run using sample data

Create a `test.cover` file in the repository root containing the sample input,
then execute:

```sh
uv run aoc -t
```

### Run using downloaded input

Execute the solution with the corresponding input file:

```sh
uv run aoc -r
```

> [!NOTE]
> Input files are store in: `puzzles/<year>/inputs/<day>.in`.


### Run a specific puzzle

Pass the year and day as arguments:

```sh
uv run aoc 2024 4
```

This executes the solution for December 4th, 2024.

## Project Structure

    .
    ├── aoc/
    │   ├── __init__.py
    │   ├── __main__.py
    │   ├── base.py
    │   ├── client.py
    │   ├── config.py
    │   ├── creator.py
    │   ├── models.py
    │   ├── solver.py
    │   └── utils.py
    ├── LICENSE
    ├── main.py
    ├── puzzles/
    │   ├── 2015/
    │   ├── ...
    │   └── 2026/
    ├── pyproject.toml
    ├── README.md
    ├── requirements.txt
    ├── settings.ini
    ├── tests/
    │   ├── 2015.in
    │   ├── ...
    │   └── 2026.in
    ├── tests.py
    └── uv.lock

## Table of Content

Explore the solutions organized by year:

- [AOC-2015](puzzles/2015/README.md)
- [AOC-2016](puzzles/2016/README.md)
- [AOC-2017](puzzles/2017/README.md)
- [AOC-2018](puzzles/2018/README.md)
- [AOC-2019](puzzles/2019/README.md)
- [AOC-2020](puzzles/2020/README.md)
- [AOC-2021](puzzles/2021/README.md)
- [AOC-2022](puzzles/2022/README.md)
- [AOC-2023](puzzles/2023/README.md)
- [AOC-2024](puzzles/2024/README.md)
- [AOC-2025](puzzles/2025/README.md)
- [AOC-2026](puzzles/2026/README.md)

## Contributing

Contributions are welcome! If you have a different solution or a more efficient
approach to any of the puzzles, feel free to make a pull request.
