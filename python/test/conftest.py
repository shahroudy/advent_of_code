import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pytest
from myutils.aoc_data import find_aoc_input_root, is_valid_aoc_answer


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


@pytest.fixture
def private_aoc(request: pytest.FixtureRequest) -> PrivateAocData:
    try:
        input_root = find_aoc_input_root()
    except FileNotFoundError as error:
        pytest.fail(str(error))

    if input_root is None:
        pytest.skip(
            "Private AoC tests require the sibling "
            "'advent_of_code_inputs_and_answers' repository or a configured "
            "aoc_inputs directory"
        )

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
    year_folder = input_root / year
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
        or not all(is_valid_aoc_answer(answer) for answer in answers)
    ):
        pytest.fail(
            "Private answer files must contain a non-empty JSON array of integers, "
            f"strings, or nested arrays: {answer_file}"
        )

    input_text = input_file.read_text(encoding="utf-8").strip()
    return PrivateAocData(str(input_file), input_text, answers)
