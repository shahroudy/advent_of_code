import json

import pytest

from myutils.aoc_data import (
    find_aoc_input_root,
    is_valid_aoc_answer,
    write_aoc_answers,
)


def test_find_aoc_input_root_prefers_environment(monkeypatch, tmp_path):
    configured_root = tmp_path / "configured"
    configured_root.mkdir()
    monkeypatch.setenv("aoc_inputs", str(configured_root))

    assert find_aoc_input_root(tmp_path / "public") == configured_root


def test_find_aoc_input_root_accepts_legacy_repository_root(monkeypatch, tmp_path):
    configured_repo = tmp_path / "advent_of_code_inputs_and_answers"
    data_root = configured_repo / "aoc_input_files"
    data_root.mkdir(parents=True)
    monkeypatch.setenv("aoc_inputs", str(configured_repo))

    assert find_aoc_input_root(tmp_path / "public") == data_root


def test_find_aoc_input_root_rejects_missing_environment_path(monkeypatch, tmp_path):
    missing_root = tmp_path / "missing"
    monkeypatch.setenv("aoc_inputs", str(missing_root))

    with pytest.raises(
        FileNotFoundError, match="aoc_inputs points to a missing directory"
    ):
        find_aoc_input_root(tmp_path / "public")


def test_find_aoc_input_root_discovers_sibling_repository(monkeypatch, tmp_path):
    public_root = tmp_path / "advent_of_code"
    sibling_root = tmp_path / "advent_of_code_inputs_and_answers"
    sibling_root.mkdir(parents=True)
    monkeypatch.delenv("aoc_inputs", raising=False)

    assert find_aoc_input_root(public_root) == sibling_root


def test_find_aoc_input_root_discovers_legacy_sibling_repository(monkeypatch, tmp_path):
    public_root = tmp_path / "advent_of_code"
    sibling_root = tmp_path / "advent_of_code_inputs_and_answers" / "aoc_input_files"
    sibling_root.mkdir(parents=True)
    monkeypatch.delenv("aoc_inputs", raising=False)

    assert find_aoc_input_root(public_root) == sibling_root


def test_find_aoc_input_root_returns_none_without_a_data_repository(
    monkeypatch, tmp_path
):
    monkeypatch.delenv("aoc_inputs", raising=False)

    assert find_aoc_input_root(tmp_path / "advent_of_code") is None


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (0, True),
        (-4, True),
        ("answer", True),
        ([1, [2, 3]], True),
        (True, False),
        (None, False),
        ([], False),
        ([1, None], False),
    ],
)
def test_is_valid_aoc_answer(value, expected):
    assert is_valid_aoc_answer(value) is expected


def test_write_aoc_answers_uses_private_input_root(monkeypatch, tmp_path):
    input_root = tmp_path / "aoc_input_files"
    input_root.mkdir()
    monkeypatch.setenv("aoc_inputs", str(input_root))

    answer_file = write_aoc_answers(2026, 4, [12, [34, 56]])

    assert answer_file == input_root / "2026" / "aoc2026_day04.json"
    assert json.loads(answer_file.read_text(encoding="utf-8")) == [12, [34, 56]]


@pytest.mark.parametrize(
    "answers",
    [
        [],
        [True],
        [None],
        [[]],
    ],
)
def test_write_aoc_answers_rejects_invalid_values(monkeypatch, tmp_path, answers):
    input_root = tmp_path / "aoc_input_files"
    input_root.mkdir()
    monkeypatch.setenv("aoc_inputs", str(input_root))

    with pytest.raises(ValueError, match="AoC answers must be"):
        write_aoc_answers(2026, 4, answers)
