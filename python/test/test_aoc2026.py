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


def test_day03_samples():
    from aoc2026.day03.d03 import FoggyForest

    assert FoggyForest("./python/aoc2026/day03/sample1.txt").number_of_grid_aligned_squares() == 2
    assert FoggyForest("./python/aoc2026/day03/sample2.txt").number_of_grid_aligned_squares() == 5
    assert FoggyForest("./python/aoc2026/day03/sample3.txt").number_of_grid_aligned_squares() == 30

    assert FoggyForest("./python/aoc2026/day03/sample4.txt").number_of_rotated_squares() == 6
    assert FoggyForest("./python/aoc2026/day03/sample5.txt").number_of_rotated_squares() == 6
    assert FoggyForest("./python/aoc2026/day03/sample6.txt").number_of_rotated_squares() == 5
    assert FoggyForest("./python/aoc2026/day03/sample7.txt").number_of_rotated_squares() == 196


def test_day03(private_aoc):
    from aoc2026.day03.d03 import FoggyForest

    test = FoggyForest(private_aoc.input_file)
    assert test.number_of_grid_aligned_squares() == private_aoc.answer(1)
    assert test.number_of_rotated_squares() == private_aoc.answer(2)


def test_day04_samples():
    from aoc2026.day04.d04 import PerilousPier

    assert PerilousPier("./python/aoc2026/day04/sample1.txt").instructions_for_all_barcode() == 16
    assert PerilousPier("./python/aoc2026/day04/sample2.txt").instructions_for_one_barcode() == 16


def test_day04(private_aoc):
    from aoc2026.day04.d04 import PerilousPier

    test = PerilousPier(private_aoc.input_file)
    assert test.instructions_for_all_barcode() == private_aoc.answer(1)
    assert test.instructions_for_one_barcode() == private_aoc.answer(2)


def test_day05_samples():
    from aoc2026.day05.d05 import RhythmicFactory

    test = RhythmicFactory("./python/aoc2026/day05/sample1.txt")
    assert test.sum_distinct_reachable_in_three_presses() == 4268
    assert test.sum_reachable_numbers_with_four_digit_limit() == 35332647


def test_day05(private_aoc):
    from aoc2026.day05.d05 import RhythmicFactory

    test = RhythmicFactory(private_aoc.input_file)
    assert test.sum_distinct_reachable_in_three_presses() == private_aoc.answer(1)
    assert test.sum_reachable_numbers_with_four_digit_limit() == private_aoc.answer(2)
