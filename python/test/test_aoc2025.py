def test_day01_samples():
    from aoc2025.day01.d01 import SecretEntrance

    test = SecretEntrance("./python/aoc2025/day01/sample1.txt")
    assert test.count_zero_ends() == 3
    assert test.count_zero_passes() == 6


def test_day01(private_aoc):
    from aoc2025.day01.d01 import SecretEntrance

    test = SecretEntrance(private_aoc.input_file)
    assert test.count_zero_ends() == private_aoc.answer(1)
    assert test.count_zero_passes() == private_aoc.answer(2)


def test_day02_samples():
    from aoc2025.day02.d02 import GiftShop

    test = GiftShop("./python/aoc2025/day02/sample1.txt")
    assert test.sum_of_invalid_ids(only_twice=True) == 1227775554
    assert test.sum_of_invalid_ids(only_twice=False) == 4174379265


def test_day02(private_aoc):
    from aoc2025.day02.d02 import GiftShop

    test = GiftShop(private_aoc.input_file)
    assert test.sum_of_invalid_ids(only_twice=True) == private_aoc.answer(1)
    assert test.sum_of_invalid_ids(only_twice=False) == private_aoc.answer(2)


def test_day03_samples():
    from aoc2025.day03.d03 import Lobby

    test = Lobby("./python/aoc2025/day03/sample1.txt")
    assert test.maximum_joltage(2) == 357
    assert test.maximum_joltage(12) == 3121910778619


def test_day03(private_aoc):
    from aoc2025.day03.d03 import Lobby

    test = Lobby(private_aoc.input_file)
    assert test.maximum_joltage(2) == private_aoc.answer(1)
    assert test.maximum_joltage(12) == private_aoc.answer(2)


def test_day04_samples():
    from aoc2025.day04.d04 import PrintingDepartment

    test = PrintingDepartment("./python/aoc2025/day04/sample1.txt")
    assert test.number_of_accessible_rolls() == 13
    assert test.number_of_removed_rolls() == 43


def test_day04(private_aoc):
    from aoc2025.day04.d04 import PrintingDepartment

    test = PrintingDepartment(private_aoc.input_file)
    assert test.number_of_accessible_rolls() == private_aoc.answer(1)
    assert test.number_of_removed_rolls() == private_aoc.answer(2)


def test_day05_samples():
    from aoc2025.day05.d05 import Cafeteria

    test = Cafeteria("./python/aoc2025/day05/sample1.txt")
    assert test.available_fresh_ingredients_count() == 3
    assert test.all_fresh_ingredients_count() == 14


def test_day05(private_aoc):
    from aoc2025.day05.d05 import Cafeteria

    test = Cafeteria(private_aoc.input_file)
    assert test.available_fresh_ingredients_count() == private_aoc.answer(1)
    assert test.all_fresh_ingredients_count() == private_aoc.answer(2)


def test_day06_samples():
    from aoc2025.day06.d06 import TrashCompactor

    test = TrashCompactor("./python/aoc2025/day06/sample1.txt")
    assert test.grand_total(False) == 4277556
    assert test.grand_total(True) == 3263827


def test_day06(private_aoc):
    from aoc2025.day06.d06 import TrashCompactor

    test = TrashCompactor(private_aoc.input_file)
    assert test.grand_total(False) == private_aoc.answer(1)
    assert test.grand_total(True) == private_aoc.answer(2)


def test_day07_samples():
    from aoc2025.day07.d07 import Laboratories

    test = Laboratories("./python/aoc2025/day07/sample1.txt")
    assert test.splits == 21
    assert test.total_paths == 40


def test_day07(private_aoc):
    from aoc2025.day07.d07 import Laboratories

    test = Laboratories(private_aoc.input_file)
    assert test.splits == private_aoc.answer(1)
    assert test.total_paths == private_aoc.answer(2)


def test_day08_samples():
    from aoc2025.day08.d08 import Playground

    test = Playground("./python/aoc2025/day08/sample1.txt", observe_at_step=10)
    assert test.three_largest_sizes == 40
    assert test.last_connection == 25272


def test_day08(private_aoc):
    from aoc2025.day08.d08 import Playground

    test = Playground(private_aoc.input_file, observe_at_step=1000)
    assert test.three_largest_sizes == private_aoc.answer(1)
    assert test.last_connection == private_aoc.answer(2)


def test_day09_samples():
    from aoc2025.day09.d09 import MovieTheater

    test = MovieTheater("./python/aoc2025/day09/sample1.txt")
    assert test.largest_rectangle() == 50
    assert test.largest_rectangle_within_contour() == 24


def test_day09(private_aoc):
    from aoc2025.day09.d09 import MovieTheater

    test = MovieTheater(private_aoc.input_file)
    assert test.largest_rectangle() == private_aoc.answer(1)
    assert test.largest_rectangle_within_contour() == private_aoc.answer(2)


def test_day10_samples():
    from aoc2025.day10.d10 import Factory

    test = Factory("./python/aoc2025/day10/sample1.txt")
    assert test.configure_the_indicator_lights() == 7
    assert test.configure_the_joltage() == 33


def test_day10(private_aoc):
    from aoc2025.day10.d10 import Factory

    test = Factory(private_aoc.input_file)
    assert test.configure_the_indicator_lights() == private_aoc.answer(1)
    assert test.configure_the_joltage() == private_aoc.answer(2)


def test_day11_samples():
    from aoc2025.day11.d11 import Reactor

    test = Reactor("./python/aoc2025/day11/sample1.txt")
    assert test.you_to_out_paths() == 5
    test = Reactor("./python/aoc2025/day11/sample2.txt")
    assert test.svr_to_out_paths_through_fft_dac() == 2


def test_day11(private_aoc):
    from aoc2025.day11.d11 import Reactor

    test = Reactor(private_aoc.input_file)
    assert test.you_to_out_paths() == private_aoc.answer(1)
    assert test.svr_to_out_paths_through_fft_dac() == private_aoc.answer(2)


def test_day12_samples():
    pass


def test_day12(private_aoc):
    from aoc2025.day12.d12 import ChristmasTreeFarm

    test = ChristmasTreeFarm(private_aoc.input_file)
    assert test.fitable_regions() == private_aoc.answer(1)
