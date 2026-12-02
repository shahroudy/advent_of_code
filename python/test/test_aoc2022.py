from aoc2022.day01.d01 import CalorieCounting
from aoc2022.day02.d02 import RockPaperScissors
from aoc2022.day03.d03 import RucksackReorganization
from aoc2022.day04.d04 import CampCleanup
from aoc2022.day05.d05 import SupplyStacks
from aoc2022.day06.d06 import TuningTrouble
from aoc2022.day07.d07 import NoSpaceLeftOnDevice
from aoc2022.day08.d08 import TreetopTreeHouse
from aoc2022.day09.d09 import RopeBridge
from aoc2022.day10.d10 import CathodeRayTube
from aoc2022.day11.d11 import MonkeyInTheMiddle
from aoc2022.day12.d12 import HillClimbingAlgorithm
from aoc2022.day13.d13 import DistressSignal
from aoc2022.day14.d14 import RegolithReservoir
from aoc2022.day15.d15 import BeaconExclusionZone

# day16
from aoc2022.day17.d17 import PyroclasticFlow
from aoc2022.day18.d18 import BoilingBoulders

# day 19
from aoc2022.day20.d20 import GrovePositioningSystem
from aoc2022.day22.d22 import MonkeyMap
from aoc2022.day23.d23 import UnstableDiffusion
from aoc2022.day24.d24 import BlizzardBasin
from aoc2022.day25.d25 import FullOfHotAir


def test_day01_samples():
    test = CalorieCounting("./python/aoc2022/day01/sample1.txt")
    assert test.max_cal_elf() == 24000
    assert test.max_cal_three_elves() == 45000


def test_day01(private_aoc):
    test = CalorieCounting(private_aoc.input_file)
    assert test.max_cal_elf() == private_aoc.answer(1)
    assert test.max_cal_three_elves() == private_aoc.answer(2)


def test_day02_samples():
    test = RockPaperScissors("./python/aoc2022/day02/sample1.txt")
    assert test.total_score_first_strategy() == 15
    assert test.total_score_second_strategy() == 12


def test_day02(private_aoc):
    test = RockPaperScissors(private_aoc.input_file)
    assert test.total_score_first_strategy() == private_aoc.answer(1)
    assert test.total_score_second_strategy() == private_aoc.answer(2)


def test_day03_samples():
    test = RucksackReorganization("./python/aoc2022/day03/sample1.txt")
    assert test.sum_of_common_items() == 157
    assert test.sum_of_badges() == 70


def test_day03(private_aoc):
    test = RucksackReorganization(private_aoc.input_file)
    assert test.sum_of_common_items() == private_aoc.answer(1)
    assert test.sum_of_badges() == private_aoc.answer(2)


def test_day04_samples():
    test = CampCleanup("./python/aoc2022/day04/sample1.txt")
    assert test.sub_super_set_count() == 2
    assert test.overlapping_count() == 4


def test_day04(private_aoc):
    test = CampCleanup(private_aoc.input_file)
    assert test.sub_super_set_count() == private_aoc.answer(1)
    assert test.overlapping_count() == private_aoc.answer(2)


def test_day05_samples():
    test = SupplyStacks("./python/aoc2022/day05/sample1.txt")
    assert test.move_one_by_one() == "CMZ"
    assert test.move_them_together() == "MCD"


def test_day05(private_aoc):
    test = SupplyStacks(private_aoc.input_file)
    assert test.move_one_by_one() == private_aoc.answer(1)
    assert test.move_them_together() == private_aoc.answer(2)


def test_day06_samples():
    test = TuningTrouble("./python/aoc2022/day06/sample1.txt")
    assert test.char_count(4) == 7
    assert test.char_count(14) == 19


def test_day06(private_aoc):
    test = TuningTrouble(private_aoc.input_file)
    assert test.char_count(4) == private_aoc.answer(1)
    assert test.char_count(14) == private_aoc.answer(2)


def test_day07_samples():
    test = NoSpaceLeftOnDevice("./python/aoc2022/day07/sample1.txt")
    assert test.sum_of_all_small_dirs() == 95437
    assert test.min_dir_size_to_delete() == 24933642


def test_day07(private_aoc):
    test = NoSpaceLeftOnDevice(private_aoc.input_file)
    assert test.sum_of_all_small_dirs() == private_aoc.answer(1)
    assert test.min_dir_size_to_delete() == private_aoc.answer(2)


def test_day08_samples():
    test = TreetopTreeHouse("./python/aoc2022/day08/sample1.txt")
    assert test.trees_visible_from_outside() == 21
    assert test.highest_scenic_score() == 8


def test_day08(private_aoc):
    test = TreetopTreeHouse(private_aoc.input_file)
    assert test.trees_visible_from_outside() == private_aoc.answer(1)
    assert test.highest_scenic_score() == private_aoc.answer(2)


def test_day09_samples():
    test = RopeBridge("./python/aoc2022/day09/sample1.txt")
    assert test.pull_the_damn_rope() == 13
    test = RopeBridge("./python/aoc2022/day09/sample2.txt")
    assert test.pull_the_damn_rope(10) == 36


def test_day09(private_aoc):
    test = RopeBridge(private_aoc.input_file)
    assert test.pull_the_damn_rope() == private_aoc.answer(1)
    assert test.pull_the_damn_rope(10) == private_aoc.answer(2)


def test_day10_samples():
    test = CathodeRayTube("./python/aoc2022/day10/sample1.txt")
    assert test.sum_signal_strengths() == 13140


def test_day10(private_aoc):
    test = CathodeRayTube(private_aoc.input_file)
    assert test.sum_signal_strengths() == private_aoc.answer(1)


def test_day11_samples():
    test = MonkeyInTheMiddle("./python/aoc2022/day11/sample1.txt")
    assert test.monkey_business(relief=True) == 10605
    assert test.monkey_business(relief=False) == 2713310158


def test_day11(private_aoc):
    test = MonkeyInTheMiddle(private_aoc.input_file)
    assert test.monkey_business(relief=True) == private_aoc.answer(1)
    assert test.monkey_business(relief=False) == private_aoc.answer(2)


def test_day12_samples():
    test = HillClimbingAlgorithm("./python/aoc2022/day12/sample1.txt")
    assert test.start_to_E_dist() == 31
    assert test.min_a_to_E_dist() == 29


def test_day12(private_aoc):
    test = HillClimbingAlgorithm(private_aoc.input_file)
    assert test.start_to_E_dist() == private_aoc.answer(1)
    assert test.min_a_to_E_dist() == private_aoc.answer(2)


def test_day13_samples():
    test = DistressSignal("./python/aoc2022/day13/sample1.txt")
    assert test.sum_of_right_ordered_signals() == 13
    assert test.decoder_key() == 140


def test_day13(private_aoc):
    test = DistressSignal(private_aoc.input_file)
    assert test.sum_of_right_ordered_signals() == private_aoc.answer(1)
    assert test.decoder_key() == private_aoc.answer(2)


def test_day14_samples():
    test = RegolithReservoir("./python/aoc2022/day14/sample1.txt")
    assert test.rested_sands(have_floor=False) == 24
    assert test.rested_sands(have_floor=True) == 93


def test_day14(private_aoc):
    test = RegolithReservoir(private_aoc.input_file)
    assert test.rested_sands(have_floor=False) == private_aoc.answer(1)
    assert test.rested_sands(have_floor=True) == private_aoc.answer(2)


def test_day15_samples():
    test = BeaconExclusionZone("./python/aoc2022/day15/sample1.txt")
    assert test.no_beacon_count_in_row() == 26
    assert test.tuning_freq_of_hidden_beacon() == 56000011


def test_day15(private_aoc):
    test = BeaconExclusionZone(private_aoc.input_file)
    assert test.no_beacon_count_in_row(2000000) == private_aoc.answer(1)
    assert test.tuning_freq_of_hidden_beacon(4000000) == private_aoc.answer(2)


def test_day17_samples():
    test = PyroclasticFlow("./python/aoc2022/day17/sample1.txt")
    assert test.calc_height_after(2022) == 3068
    assert test.calc_height_after(1000000000000) == 1514285714288


def test_day17(private_aoc):
    test = PyroclasticFlow(private_aoc.input_file)
    assert test.calc_height_after(2022) == private_aoc.answer(1)
    assert test.calc_height_after(1000000000000) == private_aoc.answer(2)


def test_day18_samples():
    test = BoilingBoulders("./python/aoc2022/day18/sample1.txt")
    assert test.open_sides() == 64
    assert test.reachable_sides() == 58


def test_day18(private_aoc):
    test = BoilingBoulders(private_aoc.input_file)
    assert test.open_sides() == private_aoc.answer(1)
    assert test.reachable_sides() == private_aoc.answer(2)


def test_day20_samples():
    test = GrovePositioningSystem("./python/aoc2022/day20/sample1.txt")
    assert test.decrypt(simple_decryption=True) == 3
    assert test.decrypt(simple_decryption=False) == 1623178306


def test_day20(private_aoc):
    test = GrovePositioningSystem(private_aoc.input_file)
    assert test.decrypt(simple_decryption=True) == private_aoc.answer(1)
    assert test.decrypt(simple_decryption=False) == private_aoc.answer(2)


# def test_day21_samples():
#     test = MonkeyMath("./python/aoc2022/day21/sample1.txt")
#     assert test.yell_root() == 152
#     assert test.match_root() == 301


# Day 21 private tests are disabled until the solver is fixed.


def test_day22_samples():
    test = MonkeyMap("./python/aoc2022/day22/sample1.txt")
    assert test.final_password() == 6032


def test_day22(private_aoc):
    test = MonkeyMap(private_aoc.input_file)
    assert test.final_password(simple_wrap=True) == private_aoc.answer(1)
    assert test.final_password(simple_wrap=False) == private_aoc.answer(2)


def test_day23_samples():
    test = UnstableDiffusion("./python/aoc2022/day23/sample1.txt")
    assert test.spread_the_elves() == (110, 20)


def test_day23(private_aoc):
    test = UnstableDiffusion(private_aoc.input_file)
    assert test.spread_the_elves() == tuple(private_aoc.answers)


def test_day24_samples():
    test = BlizzardBasin("./python/aoc2022/day24/sample1.txt")
    assert test.reach_the_goal_with_snacks() == (18, 54)


def test_day24(private_aoc):
    test = BlizzardBasin(private_aoc.input_file)
    assert test.reach_the_goal_with_snacks() == tuple(private_aoc.answers)


def test_day25_samples():
    test = FullOfHotAir("./python/aoc2022/day25/sample1.txt")
    assert test.sum_of_snafu_numbers() == "2=-1=0"


def test_day25(private_aoc):
    test = FullOfHotAir(private_aoc.input_file)
    assert test.sum_of_snafu_numbers() == private_aoc.answer(1)
