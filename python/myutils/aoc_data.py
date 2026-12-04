import json
import os
from pathlib import Path
from typing import Any


def is_valid_aoc_answer(value: Any) -> bool:
    if type(value) is int or isinstance(value, str):
        return True
    return (
        bool(value)
        and isinstance(value, list)
        and all(is_valid_aoc_answer(item) for item in value)
    )


def find_aoc_input_root(public_repo_root: Path | None = None) -> Path | None:
    if public_repo_root is None:
        public_repo_root = Path(__file__).resolve().parents[2]

    configured_root = os.getenv("aoc_inputs")
    if configured_root:
        root = Path(configured_root).expanduser()
        if not root.is_dir():
            raise FileNotFoundError(f"aoc_inputs points to a missing directory: {root}")
        data_root = root / "aoc_input_files"
        if data_root.is_dir():
            return data_root
        return root

    sibling_repo = public_repo_root.parent / "advent_of_code_inputs_and_answers"
    legacy_root = sibling_repo / "aoc_input_files"
    sibling_root = legacy_root if legacy_root.is_dir() else sibling_repo
    if sibling_root.is_dir():
        return sibling_root

    return None


def require_aoc_input_root(public_repo_root: Path | None = None) -> Path:
    input_root = find_aoc_input_root(public_repo_root)
    if input_root is None:
        raise RuntimeError(
            "AoC input data was not found. Clone the private "
            "'advent_of_code_inputs_and_answers' repository next to 'advent_of_code', "
            "or set aoc_inputs to its data root."
        )
    return input_root


def write_aoc_answers(year: int, day: int, answers: list[Any]) -> Path:
    if not 1 <= day <= 25:
        raise ValueError(f"AoC day must be between 1 and 25, got {day}")
    if (
        not isinstance(answers, list)
        or not answers
        or not all(is_valid_aoc_answer(answer) for answer in answers)
    ):
        raise ValueError(
            "AoC answers must be a non-empty list of integers, strings, or nested lists"
        )

    answer_file = require_aoc_input_root() / str(year) / f"aoc{year}_day{day:02}.json"
    answer_file.parent.mkdir(parents=True, exist_ok=True)
    answer_file.write_text(
        json.dumps(answers, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return answer_file
