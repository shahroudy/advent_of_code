import os
import re
from collections import namedtuple
from pathlib import Path

from aocd import get_data, submit

AoCData = namedtuple("AoCData", ["year", "day", "input_file"])


def get_input_data(filename: str):
    file_parts = filename.replace("\\", "/").split("/")
    day = int(re.search(r"\d+", file_parts[-2]).group(0))
    year = int(re.search(r"\d+", file_parts[-3]).group(0))

    input_root = os.getenv("aoc_inputs")
    if not input_root:
        raise RuntimeError("aoc_inputs must point to the root Advent of Code data folder")

    input_file = Path(input_root) / str(year) / f"aoc{year}_day{day:02}.txt"
    input_file.parent.mkdir(parents=True, exist_ok=True)
    if not input_file.exists() or not input_file.read_text(encoding="utf-8"):
        input_file.write_text(get_data(day=day, year=year), encoding="utf-8")
    return AoCData(year, day, str(input_file))


def submit_answer(answer, part: str, data: AoCData):
    print(f"Submitting answer for part {part} of AoC ({data.year}/{data.day}): {answer}")
    submit(answer, part=part, day=data.day, year=data.year)
