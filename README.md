![maintenance](https://img.shields.io/maintenance/yes/2024)

                 __                 __           ____                  __   
      ____ _____/ /   _____  ____  / /_   ____  / __/  _________  ____/ /__ 
     / __ `/ __  / | / / _ \/ __ \/ __/  / __ \/ /_   / ___/ __ \/ __  / _ \
    / /_/ / /_/ /| |/ /  __/ / / / /_   / /_/ / __/  / /__/ /_/ / /_/ /  __/
    \__,_/\__,_/ |___/\___/_/ /_/\__/   \____/_/     \___/\____/\__,_/\___/ 
                                                                        

# Advent of Code

Solutions for *Advent of Code* programming puzzles that can be found at
[adventofcode.com](https://adventofcode.com)

## About Advent of Code

_Advent of Code_ is an annual event where every day from December 1st to 25th,
a new programming puzzle is released. These puzzles ara a fun and challenging way
to improve programming skills.

## Start

Run `main.py` to automatically create the necessary files (readmes, Python files)
and download the input data for the puzzles:

```sh
python main.py
```

## Running the solutions

Each solution is a standalone script. To run the solution with the provided
sample data, create a file called `test.cover` (root directory) and write
the sample in there, and use the following command:

```sh
python aoc -t
```

To run the solution with the downloaded input data
(`/puzzles/<year>/inputs/<day>.in`):

```sh
python aoc -r
```

To run an specific solution, you need to provide the year and the day, for
example:

```sh
python aoc 2022 4
```

## Session cookie

Save your session cookie in an `.env` file:

```sh
AOC_COOKIE="...your session cookie"
```

To get your session cookie login on AOC and open browser's developer console and
navigate to the 'Network tab'. Get any input and look in the request headers.

## Table of Content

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

## Contributing

Contributions are welcome! If you have a different solution or a more efficient
approach to any of the puzzles, feel free to make a pull request.
