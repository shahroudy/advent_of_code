def test_day01_samples():
    from aoc2026.day01.d01 import DustyShed

    test = DustyShed("./python/aoc2026/day01/sample1.txt")
    assert test.most_common_IDs() == 186276
    assert test.least_common_IDs() == 193050


def test_day01(private_aoc):
    from aoc2026.day01.d01 import DustyShed

    test = DustyShed(private_aoc.input_file)
    assert test.most_common_IDs() == private_aoc.answer(1)
    assert test.least_common_IDs() == private_aoc.answer(2)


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


def test_day02(private_aoc):
    from aoc2026.day02.d02 import FulminatingFarmland

    test = FulminatingFarmland(private_aoc.input_file)
    assert test.robot_travel() == private_aoc.answer(1)
    assert test.max_robot_travel() == private_aoc.answer(2)
