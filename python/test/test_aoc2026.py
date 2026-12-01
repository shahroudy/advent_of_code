import os

input_folder = os.environ.get("aoc_inputs")


def test_day01_samples():
    from aoc2026.day01.d01 import DustyShed

    test = DustyShed("./python/aoc2026/day01/sample1.txt")
    assert test.most_common_IDs() == 186276
    assert test.least_common_IDs() == 193050


def test_day01():
    from aoc2026.day01.d01 import DustyShed

    test = DustyShed(f"{input_folder}/aoc2026_day01.txt")
    assert test.most_common_IDs() == 281965740
    assert test.least_common_IDs() == 143638748
