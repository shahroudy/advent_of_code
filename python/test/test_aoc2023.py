from aoc2023.day01.d01 import Trebuchet
from aoc2023.day02.d02 import CubeConundrum
from aoc2023.day03.d03 import GearRatios
from aoc2023.day04.d04 import Scratchcards
from aoc2023.day05.d05 import IfYouGiveASeedAFertilizer
from aoc2023.day06.d06 import WaitForIt
from aoc2023.day07.d07 import CamelCards
from aoc2023.day08.d08 import HauntedWasteland
from aoc2023.day09.d09 import MirageMaintenance
from aoc2023.day10.d10 import PipeMaze
from aoc2023.day11.d11 import CosmicExpansion
from aoc2023.day12.d12 import HotSprings
from aoc2023.day13.d13 import PointOfIncidence
from aoc2023.day14.d14 import ParabolicReflectorDish
from aoc2023.day15.d15 import LensLibrary
from aoc2023.day16.d16 import TheFloorWillBeLava
from aoc2023.day17.d17 import ClumsyCrucible
from aoc2023.day18.d18 import LavaductLagoon
from aoc2023.day19.d19 import Aplenty
from aoc2023.day20.d20 import PulsePropagation
from aoc2023.day21.d21 import StepCounter
from aoc2023.day22.d22 import SandSlabs
from aoc2023.day23.d23 import ALongWalk
from aoc2023.day24.d24 import NeverTellMeTheOdds
from aoc2023.day25.d25 import Snowverload


def test_day01_samples():
    test = Trebuchet("./python/aoc2023/day01/sample1.txt")
    assert test.sum_of_first_and_last_digits() == 142
    test = Trebuchet("./python/aoc2023/day01/sample2.txt")
    assert test.sum_of_first_and_last_alphanumeric_digits() == 281


def test_day01(private_aoc):
    test = Trebuchet(private_aoc.input_file)
    assert test.sum_of_first_and_last_digits() == private_aoc.answer(1)
    assert test.sum_of_first_and_last_alphanumeric_digits() == private_aoc.answer(2)


def test_day02_samples():
    test = CubeConundrum("./python/aoc2023/day02/sample1.txt")
    assert test.sum_of_possible_games() == 8
    assert test.sum_of_power_of_sets() == 2286


def test_day02(private_aoc):
    test = CubeConundrum(private_aoc.input_file)
    assert test.sum_of_possible_games() == private_aoc.answer(1)
    assert test.sum_of_power_of_sets() == private_aoc.answer(2)


def test_day03_samples():
    test = GearRatios("./python/aoc2023/day03/sample1.txt")
    assert test.sum_of_part_numbers_in_engine_schematic() == 4361
    assert test.sum_of_gear_ratios() == 467835


def test_day03(private_aoc):
    test = GearRatios(private_aoc.input_file)
    assert test.sum_of_part_numbers_in_engine_schematic() == private_aoc.answer(1)
    assert test.sum_of_gear_ratios() == private_aoc.answer(2)


def test_day04_samples():
    test = Scratchcards("./python/aoc2023/day04/sample1.txt")
    assert test.sum_of_points() == 13
    assert test.sum_of_card_copies() == 30


def test_day04(private_aoc):
    test = Scratchcards(private_aoc.input_file)
    assert test.sum_of_points() == private_aoc.answer(1)
    assert test.sum_of_card_copies() == private_aoc.answer(2)


def test_day05_samples():
    test = IfYouGiveASeedAFertilizer("./python/aoc2023/day05/sample1.txt")
    assert test.min_location_for_input_seeds() == 35
    assert test.min_location_for_input_seed_ranges() == 46


def test_day05(private_aoc):
    test = IfYouGiveASeedAFertilizer(private_aoc.input_file)
    assert test.min_location_for_input_seeds() == private_aoc.answer(1)
    assert test.min_location_for_input_seed_ranges() == private_aoc.answer(2)


def test_day06_samples():
    test = WaitForIt("./python/aoc2023/day06/sample1.txt")
    assert test.ways_to_beat_records() == 288
    assert test.ways_to_beat_the_combined_record() == 71503


def test_day06(private_aoc):
    test = WaitForIt(private_aoc.input_file)
    assert test.ways_to_beat_records() == private_aoc.answer(1)
    assert test.ways_to_beat_the_combined_record() == private_aoc.answer(2)


def test_day07_samples():
    test = CamelCards("./python/aoc2023/day07/sample1.txt")
    assert test.total_winnings() == 6440
    assert test.total_winnings(joker=True) == 5905


def test_day07(private_aoc):
    test = CamelCards(private_aoc.input_file)
    assert test.total_winnings() == private_aoc.answer(1)
    assert test.total_winnings(joker=True) == private_aoc.answer(2)


def test_day08_samples():
    test = HauntedWasteland("./python/aoc2023/day08/sample1.txt")
    assert test.navigate_human() == 2
    test = HauntedWasteland("./python/aoc2023/day08/sample2.txt")
    assert test.navigate_human() == 6
    test = HauntedWasteland("./python/aoc2023/day08/sample3.txt")
    assert test.navigate_ghost() == 6


def test_day08(private_aoc):
    test = HauntedWasteland(private_aoc.input_file)
    assert test.navigate_human() == private_aoc.answer(1)
    assert test.navigate_ghost() == private_aoc.answer(2)


def test_day09_samples():
    test = MirageMaintenance("./python/aoc2023/day09/sample1.txt")
    assert test.sum_lasts == 114
    assert test.sum_firsts == 2


def test_day09(private_aoc):
    test = MirageMaintenance(private_aoc.input_file)
    assert test.sum_lasts == private_aoc.answer(1)
    assert test.sum_firsts == private_aoc.answer(2)


def test_day10_samples():
    test = PipeMaze("./python/aoc2023/day10/sample1.txt")
    assert test.loop_length() == 4
    assert test.count_inner_points() == 1
    test = PipeMaze("./python/aoc2023/day10/sample2.txt")
    assert test.loop_length() == 8
    assert test.count_inner_points() == 1
    test = PipeMaze("./python/aoc2023/day10/sample3.txt")
    assert test.count_inner_points() == 4
    test = PipeMaze("./python/aoc2023/day10/sample4.txt")
    assert test.count_inner_points() == 8
    test = PipeMaze("./python/aoc2023/day10/sample5.txt")
    assert test.count_inner_points() == 10


def test_day10(private_aoc):
    test = PipeMaze(private_aoc.input_file)
    assert test.loop_length() == private_aoc.answer(1)
    assert test.count_inner_points() == private_aoc.answer(2)


def test_day11_samples():
    test = CosmicExpansion("./python/aoc2023/day11/sample1.txt")
    assert test.sum_distance_between_expanded_galaxies(2) == 374
    assert test.sum_distance_between_expanded_galaxies(10) == 1030
    assert test.sum_distance_between_expanded_galaxies(100) == 8410


def test_day11(private_aoc):
    test = CosmicExpansion(private_aoc.input_file)
    assert test.sum_distance_between_expanded_galaxies() == private_aoc.answer(1)
    assert test.sum_distance_between_expanded_galaxies(1000000) == private_aoc.answer(2)


def test_day12_samples():
    test = HotSprings("./python/aoc2023/day12/sample1.txt")
    assert test.sum_of_different_arrangements() == 1
    assert test.sum_of_different_arrangements(rep=5) == 1
    test = HotSprings("./python/aoc2023/day12/sample2.txt")
    assert test.sum_of_different_arrangements() == 4
    assert test.sum_of_different_arrangements(rep=5) == 16384
    test = HotSprings("./python/aoc2023/day12/sample3.txt")
    assert test.sum_of_different_arrangements() == 1
    assert test.sum_of_different_arrangements(rep=5) == 1
    test = HotSprings("./python/aoc2023/day12/sample4.txt")
    assert test.sum_of_different_arrangements() == 1
    assert test.sum_of_different_arrangements(rep=5) == 16
    test = HotSprings("./python/aoc2023/day12/sample5.txt")
    assert test.sum_of_different_arrangements() == 4
    assert test.sum_of_different_arrangements(rep=5) == 2500
    test = HotSprings("./python/aoc2023/day12/sample6.txt")
    assert test.sum_of_different_arrangements() == 10
    assert test.sum_of_different_arrangements(rep=5) == 506250


def test_day12(private_aoc):
    test = HotSprings(private_aoc.input_file)
    assert test.sum_of_different_arrangements() == private_aoc.answer(1)
    assert test.sum_of_different_arrangements(rep=5) == private_aoc.answer(2)


def test_day13_samples():
    test = PointOfIncidence("./python/aoc2023/day13/sample1.txt")
    assert test.sum_of_reflections() == 405
    assert test.sum_of_reflections(smudge_count=1) == 400


def test_day13(private_aoc):
    test = PointOfIncidence(private_aoc.input_file)
    assert test.sum_of_reflections() == private_aoc.answer(1)
    assert test.sum_of_reflections(smudge_count=1) == private_aoc.answer(2)


def test_day14_samples():
    test = ParabolicReflectorDish("./python/aoc2023/day14/sample1.txt")
    assert test.load_after_single_tilt() == 136
    assert test.load_after_a_billion_cycles() == 64


def test_day14(private_aoc):
    test = ParabolicReflectorDish(private_aoc.input_file)
    assert test.load_after_single_tilt() == private_aoc.answer(1)
    assert test.load_after_a_billion_cycles() == private_aoc.answer(2)


def test_day15_samples():
    test = LensLibrary("./python/aoc2023/day15/sample1.txt")
    assert test.input_hash() == 52
    test = LensLibrary("./python/aoc2023/day15/sample2.txt")
    assert test.input_hash() == 1320
    assert test.focusing_power_after_HASHMAP_lens_configuration() == 145


def test_day15(private_aoc):
    test = LensLibrary(private_aoc.input_file)
    assert test.input_hash() == private_aoc.answer(1)
    assert test.focusing_power_after_HASHMAP_lens_configuration() == private_aoc.answer(2)


def test_day16_samples():
    test = TheFloorWillBeLava("./python/aoc2023/day16/sample1.txt")
    assert test.top_left_beam_energized_count() == 46
    assert test.max_beam_energized_count() == 51


def test_day16(private_aoc):
    test = TheFloorWillBeLava(private_aoc.input_file)
    assert test.top_left_beam_energized_count() == private_aoc.answer(1)
    assert test.max_beam_energized_count() == private_aoc.answer(2)


def test_day17_samples():
    test = ClumsyCrucible("./python/aoc2023/day17/sample1.txt")
    assert test.minimum_heat_loss() == 102
    assert test.minimum_heat_loss(4, 10) == 94
    test = ClumsyCrucible("./python/aoc2023/day17/sample2.txt")
    assert test.minimum_heat_loss(4, 10) == 71


def test_day17(private_aoc):
    test = ClumsyCrucible(private_aoc.input_file)
    assert test.minimum_heat_loss() == private_aoc.answer(1)
    assert test.minimum_heat_loss(4, 10) == private_aoc.answer(2)


def test_day18_samples():
    test = LavaductLagoon("./python/aoc2023/day18/sample1.txt")
    assert test.digged_area() == 62
    assert test.digged_area(swapped=True) == 952408144115


def test_day18(private_aoc):
    test = LavaductLagoon(private_aoc.input_file)
    assert test.digged_area() == private_aoc.answer(1)
    assert test.digged_area(swapped=True) == private_aoc.answer(2)


def test_day19_samples():
    test = Aplenty("./python/aoc2023/day19/sample1.txt")
    assert test.sum_rating_accepted_parts() == 19114
    assert test.count_accepted_distinct_combinations() == 167409079868000


def test_day19(private_aoc):
    test = Aplenty(private_aoc.input_file)
    assert test.sum_rating_accepted_parts() == private_aoc.answer(1)
    assert test.count_accepted_distinct_combinations() == private_aoc.answer(2)


def test_day20_samples():
    test = PulsePropagation("./python/aoc2023/day20/sample1.txt")
    assert test.lmh == 32000000
    test = PulsePropagation("./python/aoc2023/day20/sample2.txt")
    assert test.lmh == 11687500


def test_day20(private_aoc):
    test = PulsePropagation(private_aoc.input_file)
    assert test.lmh == private_aoc.answer(1)
    assert test.rx_activated == private_aoc.answer(2)


def test_day21_samples():
    test = StepCounter("./python/aoc2023/day21/sample1.txt")
    assert test.simple_garden_plots_count(steps=6) == 16


def test_day21(private_aoc):
    test = StepCounter(private_aoc.input_file)
    assert test.simple_garden_plots_count(steps=64) == private_aoc.answer(1)
    assert test.garden_plots_in_indefinite_map(iterations=26501365) == private_aoc.answer(2)


def test_day22_samples():
    test = SandSlabs("./python/aoc2023/day22/sample1.txt")
    assert test.disintegrated_count == 5
    assert test.sum_falling_removing_other_bricks == 7


def test_day22(private_aoc):
    test = SandSlabs(private_aoc.input_file)
    assert test.disintegrated_count == private_aoc.answer(1)
    assert test.sum_falling_removing_other_bricks == private_aoc.answer(2)


def test_day23_samples():
    test = ALongWalk("./python/aoc2023/day23/sample1.txt")
    assert test.longest_hike() == 94
    assert test.longest_hike(slopes=False) == 154


def test_day23(private_aoc):
    test = ALongWalk(private_aoc.input_file)
    assert test.longest_hike() == private_aoc.answer(1)
    assert test.longest_hike(slopes=False) == private_aoc.answer(2)


def test_day24_samples():
    test = NeverTellMeTheOdds("./python/aoc2023/day24/sample1.txt")
    assert test.colliding_hailstone_pairs() == 2
    assert test.find_the_rock_which_smashes_all_hailstone() == 47


def test_day24(private_aoc):
    test = NeverTellMeTheOdds(private_aoc.input_file)
    assert test.colliding_hailstone_pairs(low=200000000000000, high=400000000000000) == private_aoc.answer(1)
    assert test.find_the_rock_which_smashes_all_hailstone() == private_aoc.answer(2)


def test_day25_samples():
    test = Snowverload("./python/aoc2023/day25/sample1.txt")
    assert test.cut_three_wires() == 54


def test_day25(private_aoc):
    test = Snowverload(private_aoc.input_file)
    assert test.cut_three_wires() == private_aoc.answer(1)
