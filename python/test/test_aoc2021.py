def test_day01_samples():
    from aoc2021.day01.d01 import SonarSweep

    test = SonarSweep("./python/aoc2021/day01/sample1.txt")
    assert test.depth_increments() == 7
    assert test.depth_windows_increments() == 5


def test_day01(private_aoc):
    from aoc2021.day01.d01 import SonarSweep

    test = SonarSweep(private_aoc.input_file)
    assert test.depth_increments() == private_aoc.answer(1)
    assert test.depth_windows_increments() == private_aoc.answer(2)


def test_day02_samples():
    from aoc2021.day02.d02 import Dive

    test = Dive("./python/aoc2021/day02/sample1.txt")
    assert test.final_depth() == 150
    assert test.final_depth_with_aim() == 900


def test_day02(private_aoc):
    from aoc2021.day02.d02 import Dive

    test = Dive(private_aoc.input_file)
    assert test.final_depth() == private_aoc.answer(1)
    assert test.final_depth_with_aim() == private_aoc.answer(2)


def test_day03_samples():
    from aoc2021.day03.d03 import BinaryDiagnostic

    test = BinaryDiagnostic("./python/aoc2021/day03/sample1.txt")
    assert test.power_consumption() == 198
    assert test.life_support_rating() == 230


def test_day03(private_aoc):
    from aoc2021.day03.d03 import BinaryDiagnostic

    test = BinaryDiagnostic(private_aoc.input_file)
    assert test.power_consumption() == private_aoc.answer(1)
    assert test.life_support_rating() == private_aoc.answer(2)


def test_day04_samples():
    from aoc2021.day04.d04 import GiantSquid

    test = GiantSquid("./python/aoc2021/day04/sample1.txt")
    assert test.first_winning_board_score() == 4512
    assert test.last_winning_board_score() == 1924


def test_day04(private_aoc):
    from aoc2021.day04.d04 import GiantSquid

    test = GiantSquid(private_aoc.input_file)
    assert test.first_winning_board_score() == private_aoc.answer(1)
    assert test.last_winning_board_score() == private_aoc.answer(2)


def test_day05_samples():
    from aoc2021.day05.d05 import HydrothermalVenture

    test = HydrothermalVenture("./python/aoc2021/day05/sample1.txt")
    assert test.count_overlaps(keep_diag=False) == 5
    assert test.count_overlaps(keep_diag=True) == 12


def test_day05(private_aoc):
    from aoc2021.day05.d05 import HydrothermalVenture

    test = HydrothermalVenture(private_aoc.input_file)
    assert test.count_overlaps(keep_diag=False) == private_aoc.answer(1)
    assert test.count_overlaps(keep_diag=True) == private_aoc.answer(2)


def test_day06_samples():
    from aoc2021.day06.d06 import Lanternfish

    test = Lanternfish("./python/aoc2021/day06/sample1.txt")
    assert test.lanternfish_count(18) == 26
    assert test.lanternfish_count(80) == 5934
    assert test.lanternfish_count(256) == 26984457539


def test_day06(private_aoc):
    from aoc2021.day06.d06 import Lanternfish

    test = Lanternfish(private_aoc.input_file)
    assert test.lanternfish_count(80) == private_aoc.answer(1)
    assert test.lanternfish_count(256) == private_aoc.answer(2)


def test_day07_samples():
    from aoc2021.day07.d07 import TreacheryOfWhales

    test = TreacheryOfWhales("./python/aoc2021/day07/sample1.txt")
    assert test.least_needed_fuel_to_align(constant_rate=True) == 37
    assert test.least_needed_fuel_to_align(constant_rate=False) == 168


def test_day07(private_aoc):
    from aoc2021.day07.d07 import TreacheryOfWhales

    test = TreacheryOfWhales(private_aoc.input_file)
    assert test.least_needed_fuel_to_align(constant_rate=True) == private_aoc.answer(1)
    assert test.least_needed_fuel_to_align(constant_rate=False) == private_aoc.answer(2)


def test_day08_samples():
    from aoc2021.day08.d08 import SevenSegmentSearch

    test = SevenSegmentSearch("./python/aoc2021/day08/sample2.txt")
    assert test.count_simple_digits() == 26
    test = SevenSegmentSearch("./python/aoc2021/day08/sample1.txt")
    assert test.sum_of_all_output_values() == 5353
    test = SevenSegmentSearch("./python/aoc2021/day08/sample2.txt")
    assert test.sum_of_all_output_values() == 61229


def test_day08(private_aoc):
    from aoc2021.day08.d08 import SevenSegmentSearch

    test = SevenSegmentSearch(private_aoc.input_file)
    assert test.count_simple_digits() == private_aoc.answer(1)
    assert test.sum_of_all_output_values() == private_aoc.answer(2)


def test_day09_samples():
    from aoc2021.day09.d09 import SmokeBasin

    test = SmokeBasin("./python/aoc2021/day09/sample1.txt")
    assert test.sum_of_low_point_risk_levels() == 15
    assert test.three_largest_basins() == 1134


def test_day09(private_aoc):
    from aoc2021.day09.d09 import SmokeBasin

    test = SmokeBasin(private_aoc.input_file)
    assert test.sum_of_low_point_risk_levels() == private_aoc.answer(1)
    assert test.three_largest_basins() == private_aoc.answer(2)


def test_day10_samples():
    from aoc2021.day10.d10 import SyntaxScoring

    test = SyntaxScoring("./python/aoc2021/day10/sample1.txt")
    assert test.total_syntax_error_score() == 26397
    assert test.middle_incomplete_score() == 288957


def test_day10(private_aoc):
    from aoc2021.day10.d10 import SyntaxScoring

    test = SyntaxScoring(private_aoc.input_file)
    assert test.total_syntax_error_score() == private_aoc.answer(1)
    assert test.middle_incomplete_score() == private_aoc.answer(2)


def test_day11_samples():
    from aoc2021.day11.d11 import DumboOctopus

    test = DumboOctopus("./python/aoc2021/day11/sample1.txt")
    assert test.flash_count(step_count=2) == 9

    test = DumboOctopus("./python/aoc2021/day11/sample2.txt")
    assert test.flash_count() == 1656
    assert test.first_step_of_all_flash() == 195


def test_day11(private_aoc):
    from aoc2021.day11.d11 import DumboOctopus

    test = DumboOctopus(private_aoc.input_file)
    assert test.flash_count() == private_aoc.answer(1)
    assert test.first_step_of_all_flash() == private_aoc.answer(2)


def test_day12_samples():
    from aoc2021.day12.d12 import PassagePathing

    test = PassagePathing("./python/aoc2021/day12/sample1.txt")
    assert test.path_count(allowed_repeats=0) == 10
    assert test.path_count(allowed_repeats=1) == 36

    test = PassagePathing("./python/aoc2021/day12/sample2.txt")
    assert test.path_count(allowed_repeats=0) == 19
    assert test.path_count(allowed_repeats=1) == 103

    test = PassagePathing("./python/aoc2021/day12/sample3.txt")
    assert test.path_count(allowed_repeats=0) == 226
    assert test.path_count(allowed_repeats=1) == 3509


def test_day12(private_aoc):
    from aoc2021.day12.d12 import PassagePathing

    test = PassagePathing(private_aoc.input_file)
    assert test.path_count(allowed_repeats=0) == private_aoc.answer(1)
    assert test.path_count(allowed_repeats=1) == private_aoc.answer(2)


def test_day13_samples():
    from aoc2021.day13.d13 import TransparentOrigami

    test = TransparentOrigami("./python/aoc2021/day13/sample1.txt")
    assert test.point_count_after_first_fold() == 17
    assert test.code_after_all_folds() == "#####\n#...#\n#...#\n#...#\n#####"


def test_day13(private_aoc):
    from aoc2021.day13.d13 import TransparentOrigami

    test = TransparentOrigami(private_aoc.input_file)
    assert test.point_count_after_first_fold() == private_aoc.answer(1)
    assert test.code_after_all_folds() == (
        private_aoc.answer(2)
    )


def test_day14_samples():
    from aoc2021.day14.d14 import ExtendedPolymerization

    test = ExtendedPolymerization("./python/aoc2021/day14/sample1.txt")
    assert test.quantity_difference_between_most_and_least_common(steps=0) == 1
    assert test.quantity_difference_between_most_and_least_common(steps=1) == 1
    assert test.quantity_difference_between_most_and_least_common(steps=10) == 1588
    assert test.quantity_difference_between_most_and_least_common(steps=40) == 2188189693529


def test_day14(private_aoc):
    from aoc2021.day14.d14 import ExtendedPolymerization

    test = ExtendedPolymerization(private_aoc.input_file)
    assert test.quantity_difference_between_most_and_least_common(steps=10) == private_aoc.answer(1)
    assert test.quantity_difference_between_most_and_least_common(steps=40) == private_aoc.answer(2)


def test_day15_samples():
    from aoc2021.day15.d15 import Chiton

    test = Chiton("./python/aoc2021/day15/sample1.txt")
    assert test.lowest_total_risk(extend_map=False) == 40
    assert test.lowest_total_risk(extend_map=True) == 315


def test_day15(private_aoc):
    from aoc2021.day15.d15 import Chiton

    test = Chiton(private_aoc.input_file)
    assert test.lowest_total_risk(extend_map=False) == private_aoc.answer(1)
    assert test.lowest_total_risk(extend_map=True) == private_aoc.answer(2)


def test_day16_samples():
    from aoc2021.day16.d16 import PacketDecoder

    assert PacketDecoder("./python/aoc2021/day16/sample1.txt").sum_of_packet_versions == 6
    assert PacketDecoder("./python/aoc2021/day16/sample2.txt").sum_of_packet_versions == 16
    assert PacketDecoder("./python/aoc2021/day16/sample3.txt").sum_of_packet_versions == 12
    assert PacketDecoder("./python/aoc2021/day16/sample4.txt").sum_of_packet_versions == 23
    assert PacketDecoder("./python/aoc2021/day16/sample5.txt").sum_of_packet_versions == 31

    assert PacketDecoder("./python/aoc2021/day16/sample1.txt").root_packet_value() == 2021
    assert PacketDecoder("./python/aoc2021/day16/sample6.txt").root_packet_value() == 3
    assert PacketDecoder("./python/aoc2021/day16/sample7.txt").root_packet_value() == 54
    assert PacketDecoder("./python/aoc2021/day16/sample8.txt").root_packet_value() == 7
    assert PacketDecoder("./python/aoc2021/day16/sample9.txt").root_packet_value() == 9
    assert PacketDecoder("./python/aoc2021/day16/sample10.txt").root_packet_value() == 1
    assert PacketDecoder("./python/aoc2021/day16/sample11.txt").root_packet_value() == 0
    assert PacketDecoder("./python/aoc2021/day16/sample12.txt").root_packet_value() == 0
    assert PacketDecoder("./python/aoc2021/day16/sample13.txt").root_packet_value() == 1


def test_day16(private_aoc):
    from aoc2021.day16.d16 import PacketDecoder

    test = PacketDecoder(private_aoc.input_file)
    assert test.sum_of_packet_versions == private_aoc.answer(1)
    assert test.root_packet_value() == private_aoc.answer(2)


def test_day17_samples():
    from aoc2021.day17.d17 import TrickShot

    test = TrickShot("./python/aoc2021/day17/sample1.txt")
    assert test.highest_y == 45
    assert test.shot_count == 112


def test_day17(private_aoc):
    from aoc2021.day17.d17 import TrickShot

    test = TrickShot(private_aoc.input_file)
    assert test.highest_y == private_aoc.answer(1)
    assert test.shot_count == private_aoc.answer(2)


def test_day18_samples():
    from aoc2021.day18.d18 import Snailfish

    test = Snailfish("./python/aoc2021/day18/sample1.txt")
    assert test.final_sum() == 4140
    assert test.max_sum_of_pairs() == 3993


def test_day18(private_aoc):
    from aoc2021.day18.d18 import Snailfish

    test = Snailfish(private_aoc.input_file)
    assert test.final_sum() == private_aoc.answer(1)
    assert test.max_sum_of_pairs() == private_aoc.answer(2)


def test_day19_samples():
    from aoc2021.day19.d19 import BeaconScanner

    test1 = BeaconScanner("./python/aoc2021/day19/sample1.txt")
    assert test1.count_all_beacons() == 79
    assert test1.max_distance_between_scanners() == 3621


def test_day19(private_aoc):
    from aoc2021.day19.d19 import BeaconScanner

    test1 = BeaconScanner(private_aoc.input_file)
    assert test1.count_all_beacons() == private_aoc.answer(1)
    assert test1.max_distance_between_scanners() == private_aoc.answer(2)


def test_day20_samples():
    from aoc2021.day20.d20 import TrenchMap

    test1 = TrenchMap("./python/aoc2021/day20/sample1.txt")
    assert test1.enhance(2) == 35
    assert test1.enhance(50) == 3351


def test_day20(private_aoc):
    from aoc2021.day20.d20 import TrenchMap

    test1 = TrenchMap(private_aoc.input_file)
    assert test1.enhance(2) == private_aoc.answer(1)
    assert test1.enhance(50) == private_aoc.answer(2)


def test_day21_samples():
    from aoc2021.day21.d21 import DiracDice

    test = DiracDice("./python/aoc2021/day21/sample1.txt")
    assert test.deterministic_dice() == 739785
    assert test.quantum_dice() == 444356092776315


def test_day21(private_aoc):
    from aoc2021.day21.d21 import DiracDice

    puzzle = DiracDice(private_aoc.input_file)
    assert puzzle.deterministic_dice() == private_aoc.answer(1)
    assert puzzle.quantum_dice() == private_aoc.answer(2)


def test_day22_samples():
    from aoc2021.day22.d22 import ReactorReboot

    test1 = ReactorReboot("./python/aoc2021/day22/sample1.txt")
    assert test1.on_cube_count(is_init=True) == 39
    test2 = ReactorReboot("./python/aoc2021/day22/sample2.txt")
    assert test2.on_cube_count(is_init=True) == 590784
    test3 = ReactorReboot("./python/aoc2021/day22/sample3.txt")
    assert test3.on_cube_count(is_init=True) == 474140
    assert test3.on_cube_count() == 2758514936282235


def test_day22(private_aoc):
    from aoc2021.day22.d22 import ReactorReboot

    puzzle = ReactorReboot(private_aoc.input_file)
    assert puzzle.on_cube_count(is_init=True) == private_aoc.answer(1)
    assert puzzle.on_cube_count() == private_aoc.answer(2)


def test_day23_samples():
    from aoc2021.day23.d23 import Amphipod

    test1 = Amphipod("./python/aoc2021/day23/sample1.txt")
    assert test1.search_minimum_energy(insert_extra=False) == 12521
    assert test1.search_minimum_energy(insert_extra=True) == 44169


def test_day23(private_aoc):
    from aoc2021.day23.d23 import Amphipod

    puzzle = Amphipod(private_aoc.input_file)
    assert puzzle.search_minimum_energy(insert_extra=False) == private_aoc.answer(1)
    assert puzzle.search_minimum_energy(insert_extra=True) == private_aoc.answer(2)
