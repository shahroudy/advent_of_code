# Advent of Code
### My solutions to the puzzles in [Advent of Code](https://adventofcode.com/)

I use Python to solve the puzzles.

To be able to run the scripts, you may need to install the provided code as a package:

```
cd advent_of_code/python
python3 -m pip install -e .
```

Then you need to `cd` to each folder and run the scripts from there, e.g.
```
cd aoc2015/day01
python3 d01.py
```

### PyTest Setup
Set the `aoc_inputs` environment variable to the root Advent of Code data folder. Organize that
folder by year, with each year containing both its input and answer files:

```text
<aoc_inputs>/
├── 2015/
│   ├── aoc2015_day01.txt
│   └── aoc2015_day01.json
└── 2026/
    ├── aoc2026_day01.txt
    └── aoc2026_day01.json
```

Each answer file must contain a non-empty JSON array in part order, for example `[12, 345]`.
Use a nested array when one part itself has a structured result, such as a coordinate pair.

The sample tests always run. Private-input tests are skipped when `aoc_inputs` is not configured.

## [Advent of Code 2015 Solutions](./python/aoc2015/README.md)
## [Advent of Code 2016 Solutions](./python/aoc2016/README.md)
## [Advent of Code 2017 Solutions](./python/aoc2017/README.md)
## [Advent of Code 2018 Solutions](./python/aoc2018/README.md)
## [Advent of Code 2019 Solutions](./python/aoc2019/README.md)
## [Advent of Code 2020 Solutions](./python/aoc2020/README.md)
## [Advent of Code 2021 Solutions](./python/aoc2021/README.md)
## [Advent of Code 2022 Solutions](./python/aoc2022/README.md)
## [Advent of Code 2023 Solutions](./python/aoc2023/README.md)
## [Advent of Code 2024 Solutions](./python/aoc2024/README.md)
## [Advent of Code 2025 Solutions](./python/aoc2025/README.md)
## [Advent of Code 2026 Solutions](./python/aoc2026/README.md)
