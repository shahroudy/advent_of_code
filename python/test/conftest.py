import json
import os
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pytest


@dataclass(frozen=True)
class PrivateAocData:
    input_file: str
    input_text: str
    answers: list[Any]

    def answer(self, part: int) -> Any:
        if part < 1:
            pytest.fail(f"Private answer part must be positive, got {part}")
        try:
            return self.answers[part - 1]
        except IndexError:
            pytest.fail(f"Private answer file does not contain part {part}")


def _answer_values_are_valid(value: Any) -> bool:
    if type(value) is int or isinstance(value, str):
        return True
    return bool(value) and isinstance(value, list) and all(
        _answer_values_are_valid(item) for item in value
    )


@pytest.fixture
def private_aoc(request: pytest.FixtureRequest) -> PrivateAocData:
    input_root = os.getenv("aoc_inputs")
    if not input_root:
        pytest.skip("Private AoC tests require aoc_inputs to be configured")

    module_match = re.fullmatch(
        r"test_aoc(?P<year>\d{4})", Path(request.module.__file__).stem
    )
    day_match = re.fullmatch(
        r"test_day(?P<day>\d{2})(?:_.+)?", request.node.name
    )
    if not module_match or not day_match:
        pytest.fail("The private_aoc fixture requires a test_aocYYYY/test_dayDD name")

    year = module_match.group("year")
    day = day_match.group("day")
    year_folder = Path(input_root) / year
    input_file = year_folder / f"aoc{year}_day{day}.txt"
    answer_file = year_folder / f"aoc{year}_day{day}.json"

    if not input_file.is_file():
        pytest.fail(f"Private input file does not exist: {input_file}")
    if not answer_file.is_file():
        pytest.fail(f"Private answer file does not exist: {answer_file}")

    try:
        answers = json.loads(answer_file.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        pytest.fail(f"Private answer file contains invalid JSON: {answer_file}: {error}")

    if (
        not isinstance(answers, list)
        or not answers
        or not all(_answer_values_are_valid(answer) for answer in answers)
    ):
        pytest.fail(
            "Private answer files must contain a non-empty JSON array of integers, "
            f"strings, or nested arrays: {answer_file}"
        )

    input_text = input_file.read_text(encoding="utf-8").strip()
    return PrivateAocData(str(input_file), input_text, answers)
