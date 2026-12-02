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


def test_day02_samples():
    from aoc2026.day02.d02 import FulminatingFarmland

    assert FulminatingFarmland("./python/aoc2026/day02/sample1.txt").robot_travel() == 16
    assert FulminatingFarmland("./python/aoc2026/day02/sample2.txt").robot_travel() == 11
    assert FulminatingFarmland("./python/aoc2026/day02/sample3.txt").robot_travel() == 30
    assert FulminatingFarmland("./python/aoc2026/day02/sample4.txt").robot_travel() == 35

    assert FulminatingFarmland("./python/aoc2026/day02/sample5.txt").max_robot_travel() == 32
    assert FulminatingFarmland("./python/aoc2026/day02/sample6.txt").max_robot_travel() == 33
    assert FulminatingFarmland("./python/aoc2026/day02/sample7.txt").max_robot_travel() == 55
    assert FulminatingFarmland("./python/aoc2026/day02/sample8.txt").max_robot_travel() == 103


def test_day02():
    from aoc2026.day02.d02 import FulminatingFarmland

    test = FulminatingFarmland(f"{input_folder}/aoc2026_day02.txt")
    assert test.robot_travel() == 3665
    assert test.max_robot_travel() == 6031
