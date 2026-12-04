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

### Portable VS Code and Copilot setup

Clone this repository and the private data repository as siblings with the default folder names:

```text
<parent>/
├── advent_of_code/
└── advent_of_code_inputs_and_answers/
    └── YYYY/
```

Open `advent-of-code.code-workspace`. It loads both repositories in one VS Code window and
recommends the Python, Pylance, and Copilot extensions. The Python data helpers and pytest fixture
automatically discover `../advent_of_code_inputs_and_answers`.

If the private repository is cloned elsewhere or has a different name, set `aoc_inputs` to either
the private repository root. An explicitly configured `aoc_inputs` path takes precedence. The
legacy `aoc_input_files` layout is also supported.

### PyTest Setup

The private data root is organized by year. For every day with private data, its year folder
contains a text input file and a JSON answer file. Use a two-digit day number in both filenames:

```text
<resolved data root>/
├── 2015/
│   ├── aoc2015_day01.txt
│   └── aoc2015_day01.json
└── 2026/
    ├── aoc2026_day01.txt
    ├── aoc2026_day01.json
    ├── aoc2026_day02.txt
    ├── aoc2026_day02.json
    └── ...
```

The `.txt` file contains that day's puzzle input. The `.json` file contains a non-empty JSON
array of accepted answers in part order, for example `[12, 345]` for parts 1 and 2. Use a nested
array when one part itself has a structured result, such as a coordinate pair. Add files only for
days whose private input and accepted answers are available; the folder does not need placeholder
files for all 25 days.

The sample tests always run. Private-input tests are skipped only when neither the environment
variable nor the standard sibling repository can be found. A configured path that is missing is
reported as an error.

### Creating a day with Copilot

Invoke `/create-aoc-day` to copy the day template for today's date, or specify the target:

```text
/create-aoc-day 2026 04
```

The skill copies `python/myutils/day00` into the year's folder and renames both Python scripts.
It also creates an empty private input file, and asks before proceeding if the target day or
private input already exists. The private answer JSON is created once accepted answers are supplied.

### Finishing a solved day with Copilot

After a solution passes its samples and both answers are accepted, invoke the repository skill in
a fresh Copilot chat:

```text
/finish-aoc-day 2026 04 accepted answers [123, 456]
```

The workflow cleans imports, adds the day's sample and private-input pytest cases, writes the
confirmed JSON answers into the private repository, runs focused validation, and posts a review
with algorithm and code-improvement suggestions. Never provide unconfirmed values as accepted
answers.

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
