import argparse
import json
import sys
from pathlib import Path
from typing import Any

REPOSITORY_ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(REPOSITORY_ROOT / "python"))


def parse_answers(raw_answers: str) -> list[Any]:
    try:
        answers = json.loads(raw_answers)
    except json.JSONDecodeError as error:
        raise argparse.ArgumentTypeError(
            f"answers must be valid JSON: {error.msg}"
        ) from error
    if not isinstance(answers, list):
        raise argparse.ArgumentTypeError("answers must be a JSON array")
    return answers


def main() -> None:
    import myutils.aoc_data as aoc_data  # pyright: ignore[reportMissingImports]

    parser = argparse.ArgumentParser(
        description="Store user-confirmed Advent of Code answers in the private data repository."
    )
    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int)
    parser.add_argument("answers", type=parse_answers)
    arguments = parser.parse_args()

    try:
        answer_file = aoc_data.write_aoc_answers(
            arguments.year,
            arguments.day,
            arguments.answers,
        )
    except (FileNotFoundError, RuntimeError, ValueError) as error:
        parser.error(str(error))

    print(answer_file)


if __name__ == "__main__":
    main()
