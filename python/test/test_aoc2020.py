def test_day01_samples():
    from aoc2020.day01.d01 import ReportRepair

    test = ReportRepair("./python/aoc2020/day01/sample1.txt")
    assert test.multiplication_of_two() == 514579
    assert test.multiplication_of_three() == 241861950


def test_day01(private_aoc):
    from aoc2020.day01.d01 import ReportRepair

    test = ReportRepair(private_aoc.input_file)
    assert test.multiplication_of_two() == private_aoc.answer(1)
    assert test.multiplication_of_three() == private_aoc.answer(2)


def test_day02_samples():
    from aoc2020.day02.d02 import PasswordPhilosophy

    test = PasswordPhilosophy("./python/aoc2020/day02/sample1.txt")
    assert test.valid_passwords_count() == 2
    assert test.valid_passwords_position() == 1


def test_day02(private_aoc):
    from aoc2020.day02.d02 import PasswordPhilosophy

    test = PasswordPhilosophy(private_aoc.input_file)
    assert test.valid_passwords_count() == private_aoc.answer(1)
    assert test.valid_passwords_position() == private_aoc.answer(2)


def test_day03_samples():
    from aoc2020.day03.d03 import TobogganTrajectory

    test = TobogganTrajectory("./python/aoc2020/day03/sample1.txt")
    assert test.tree_count() == 7
    assert test.multiplication_of_tree_counts_for_all_slopes() == 336


def test_day03(private_aoc):
    from aoc2020.day03.d03 import TobogganTrajectory

    test = TobogganTrajectory(private_aoc.input_file)
    assert test.tree_count() == private_aoc.answer(1)
    assert test.multiplication_of_tree_counts_for_all_slopes() == private_aoc.answer(2)


def test_day04_samples():
    from aoc2020.day04.d04 import PassportProcessing

    test = PassportProcessing("./python/aoc2020/day04/sample1.txt")
    assert test.passports_with_required_fields() == 2
    test = PassportProcessing("./python/aoc2020/day04/sample2.txt")
    assert test.fully_valid_passports() == 0
    test = PassportProcessing("./python/aoc2020/day04/sample3.txt")
    assert test.fully_valid_passports() == 4


def test_day04(private_aoc):
    from aoc2020.day04.d04 import PassportProcessing

    test = PassportProcessing(private_aoc.input_file)
    assert test.passports_with_required_fields() == private_aoc.answer(1)
    assert test.fully_valid_passports() == private_aoc.answer(2)


def test_day05_samples():
    from aoc2020.day05.d05 import BinaryBoarding

    test = BinaryBoarding("./python/aoc2020/day05/sample1.txt")
    assert test.maximum_seat_id() == 357
    test = BinaryBoarding("./python/aoc2020/day05/sample2.txt")
    assert test.maximum_seat_id() == 820


def test_day05(private_aoc):
    from aoc2020.day05.d05 import BinaryBoarding

    test = BinaryBoarding(private_aoc.input_file)
    assert test.maximum_seat_id() == private_aoc.answer(1)
    assert test.id_of_my_seat() == private_aoc.answer(2)


def test_day06_samples():
    from aoc2020.day06.d06 import CustomCustoms

    test = CustomCustoms("./python/aoc2020/day06/sample1.txt")
    assert test.count_anyone_answered() == 11
    assert test.count_everyone_answered() == 6


def test_day06(private_aoc):
    from aoc2020.day06.d06 import CustomCustoms

    test = CustomCustoms(private_aoc.input_file)
    assert test.count_anyone_answered() == private_aoc.answer(1)
    assert test.count_everyone_answered() == private_aoc.answer(2)


def test_day07_samples():
    from aoc2020.day07.d07 import HandyHaversacks

    test = HandyHaversacks("./python/aoc2020/day07/sample1.txt")
    assert test.bag_colors_containing_shiny_gold() == 4
    assert test.number_of_bags_inside_a_shiny_gold() == 32
    test = HandyHaversacks("./python/aoc2020/day07/sample2.txt")
    assert test.number_of_bags_inside_a_shiny_gold() == 126


def test_day07(private_aoc):
    from aoc2020.day07.d07 import HandyHaversacks

    test = HandyHaversacks(private_aoc.input_file)
    assert test.bag_colors_containing_shiny_gold() == private_aoc.answer(1)
    assert test.number_of_bags_inside_a_shiny_gold() == private_aoc.answer(2)


def test_day08_samples():
    from aoc2020.day08.d08 import HandheldHalting

    test = HandheldHalting("./python/aoc2020/day08/sample1.txt")
    assert test.acc_value_before_looping() == 5
    assert test.acc_value_after_proper_termination() == 8


def test_day08(private_aoc):
    from aoc2020.day08.d08 import HandheldHalting

    test = HandheldHalting(private_aoc.input_file)
    assert test.acc_value_before_looping() == private_aoc.answer(1)
    assert test.acc_value_after_proper_termination() == private_aoc.answer(2)


def test_day09_samples():
    from aoc2020.day09.d09 import EncodingError

    test = EncodingError("./python/aoc2020/day09/sample1.txt", 5)
    assert test.first_invalid == 127
    assert test.encryption_weakness() == 62


def test_day09(private_aoc):
    from aoc2020.day09.d09 import EncodingError

    test = EncodingError(private_aoc.input_file)
    assert test.first_invalid == private_aoc.answer(1)
    assert test.encryption_weakness() == private_aoc.answer(2)


def test_day10_samples():
    from aoc2020.day10.d10 import AdapterArray

    test = AdapterArray("./python/aoc2020/day10/sample1.txt")
    assert test.difference_count_multiplications() == 35
    assert test.count_all_possible_ways() == 8
    test = AdapterArray("./python/aoc2020/day10/sample2.txt")
    assert test.difference_count_multiplications() == 220
    assert test.count_all_possible_ways() == 19208


def test_day10(private_aoc):
    from aoc2020.day10.d10 import AdapterArray

    test = AdapterArray(private_aoc.input_file)
    assert test.difference_count_multiplications() == private_aoc.answer(1)
    assert test.count_all_possible_ways() == private_aoc.answer(2)


def test_day11_samples():
    from aoc2020.day11.d11 import SeatingSystem

    test = SeatingSystem("./python/aoc2020/day11/sample1.txt")
    assert test.occupied_seats_after_equilibrium(False) == 37
    assert test.occupied_seats_after_equilibrium(True) == 26


def test_day11(private_aoc):
    from aoc2020.day11.d11 import SeatingSystem

    test = SeatingSystem(private_aoc.input_file)
    assert test.occupied_seats_after_equilibrium(False) == private_aoc.answer(1)
    assert test.occupied_seats_after_equilibrium(True) == private_aoc.answer(2)


def test_day12_samples():
    from aoc2020.day12.d12 import RainRisk

    test = RainRisk("./python/aoc2020/day12/sample1.txt")
    assert test.move_ship() == 25
    assert test.move_ship_with_waypoint() == 286


def test_day12(private_aoc):
    from aoc2020.day12.d12 import RainRisk

    test = RainRisk(private_aoc.input_file)
    assert test.move_ship() == private_aoc.answer(1)
    assert test.move_ship_with_waypoint() == private_aoc.answer(2)


def test_day13_samples():
    from aoc2020.day13.d13 import ShuttleSearch

    assert ShuttleSearch("./python/aoc2020/day13/sample1.txt").earliest_bus() == 295
    assert ShuttleSearch("./python/aoc2020/day13/sample1.txt").earliest_match_time() == 1068781
    assert ShuttleSearch("./python/aoc2020/day13/sample2.txt").earliest_match_time() == 3417
    assert ShuttleSearch("./python/aoc2020/day13/sample3.txt").earliest_match_time() == 754018
    assert ShuttleSearch("./python/aoc2020/day13/sample4.txt").earliest_match_time() == 779210
    assert ShuttleSearch("./python/aoc2020/day13/sample5.txt").earliest_match_time() == 1261476
    assert ShuttleSearch("./python/aoc2020/day13/sample6.txt").earliest_match_time() == 1202161486


def test_day13(private_aoc):
    from aoc2020.day13.d13 import ShuttleSearch

    test = ShuttleSearch(private_aoc.input_file)
    assert test.earliest_bus() == private_aoc.answer(1)
    assert test.earliest_match_time() == private_aoc.answer(2)


def test_day14_samples():
    from aoc2020.day14.d14 import DockingData
    from aoc2020.day14.d14_str import DockingData as DockingDataStr

    assert DockingData("./python/aoc2020/day14/sample1.txt").sum_after_value_decode() == 165
    assert DockingData("./python/aoc2020/day14/sample2.txt").sum_after_address_decode() == 208

    assert DockingDataStr("./python/aoc2020/day14/sample1.txt").sum_after_value_decode() == 165
    assert DockingDataStr("./python/aoc2020/day14/sample2.txt").sum_after_address_decode() == 208


def test_day14(private_aoc):
    from aoc2020.day14.d14 import DockingData
    from aoc2020.day14.d14_str import DockingData as DockingDataStr

    test = DockingData(private_aoc.input_file)
    assert test.sum_after_value_decode() == private_aoc.answer(1)
    assert test.sum_after_address_decode() == private_aoc.answer(2)
    test = DockingDataStr(private_aoc.input_file)
    assert test.sum_after_value_decode() == private_aoc.answer(1)
    assert test.sum_after_address_decode() == private_aoc.answer(2)


def test_day15_samples():
    from aoc2020.day15.d15 import RambunctiousRecitation

    test = RambunctiousRecitation("./python/aoc2020/day15/sample1.txt")
    assert test.whats_nth_spoken_number(2020) == 436
    assert test.whats_nth_spoken_number(30000000) == 175594
    test = RambunctiousRecitation("./python/aoc2020/day15/sample2.txt")
    assert test.whats_nth_spoken_number(2020) == 1
    assert test.whats_nth_spoken_number(30000000) == 2578
    test = RambunctiousRecitation("./python/aoc2020/day15/sample3.txt")
    assert test.whats_nth_spoken_number(2020) == 10
    assert test.whats_nth_spoken_number(30000000) == 3544142
    test = RambunctiousRecitation("./python/aoc2020/day15/sample4.txt")
    assert test.whats_nth_spoken_number(2020) == 27
    assert test.whats_nth_spoken_number(30000000) == 261214
    test = RambunctiousRecitation("./python/aoc2020/day15/sample5.txt")
    assert test.whats_nth_spoken_number(2020) == 78
    assert test.whats_nth_spoken_number(30000000) == 6895259
    test = RambunctiousRecitation("./python/aoc2020/day15/sample6.txt")
    assert test.whats_nth_spoken_number(2020) == 438
    assert test.whats_nth_spoken_number(30000000) == 18
    test = RambunctiousRecitation("./python/aoc2020/day15/sample7.txt")
    assert test.whats_nth_spoken_number(2020) == 1836
    assert test.whats_nth_spoken_number(30000000) == 362


def test_day15(private_aoc):
    from aoc2020.day15.d15 import RambunctiousRecitation

    test = RambunctiousRecitation(private_aoc.input_file)
    assert test.whats_nth_spoken_number(2020) == private_aoc.answer(1)
    assert test.whats_nth_spoken_number(30000000) == private_aoc.answer(2)


def test_day16_samples():
    from aoc2020.day16.d16 import TicketTranslation

    test = TicketTranslation("./python/aoc2020/day16/sample1.txt")
    assert test.ticket_scanning_error_rate == 71


def test_day16(private_aoc):
    from aoc2020.day16.d16 import TicketTranslation

    test = TicketTranslation(private_aoc.input_file)
    assert test.ticket_scanning_error_rate == private_aoc.answer(1)
    assert test.departure == private_aoc.answer(2)


def test_day17_samples():
    from aoc2020.day17.d17 import ConwayCubes

    assert ConwayCubes("./python/aoc2020/day17/sample1.txt").calculate_active_cubes_in_3D() == 112
    assert ConwayCubes("./python/aoc2020/day17/sample1.txt").calculate_active_cubes_in_4D() == 848


def test_day17(private_aoc):
    from aoc2020.day17.d17 import ConwayCubes

    test = ConwayCubes(private_aoc.input_file)
    assert test.calculate_active_cubes_in_3D() == private_aoc.answer(1)
    assert test.calculate_active_cubes_in_4D() == private_aoc.answer(2)


def test_day18_samples():
    from aoc2020.day18.d18 import OperationOrder

    assert OperationOrder("./python/aoc2020/day18/sample1.txt").homework() == 71
    assert OperationOrder("./python/aoc2020/day18/sample1.txt").homework_advanced() == 231
    assert OperationOrder("./python/aoc2020/day18/sample2.txt").homework() == 26
    assert OperationOrder("./python/aoc2020/day18/sample2.txt").homework_advanced() == 46
    assert OperationOrder("./python/aoc2020/day18/sample3.txt").homework() == 437
    assert OperationOrder("./python/aoc2020/day18/sample3.txt").homework_advanced() == 1445
    assert OperationOrder("./python/aoc2020/day18/sample4.txt").homework() == 12240
    assert OperationOrder("./python/aoc2020/day18/sample4.txt").homework_advanced() == 669060
    assert OperationOrder("./python/aoc2020/day18/sample5.txt").homework() == 13632
    assert OperationOrder("./python/aoc2020/day18/sample5.txt").homework_advanced() == 23340


def test_day18(private_aoc):
    from aoc2020.day18.d18 import OperationOrder

    test = OperationOrder(private_aoc.input_file)
    assert test.homework() == private_aoc.answer(1)
    assert test.homework_advanced() == private_aoc.answer(2)


def test_day19_samples():
    from aoc2020.day19.d19 import MonsterMessages

    assert MonsterMessages("./python/aoc2020/day19/sample1.txt").count_matching_simple() == 2
    assert MonsterMessages("./python/aoc2020/day19/sample2.txt").count_matching_simple() == 3
    assert MonsterMessages("./python/aoc2020/day19/sample2.txt").count_matching_looped() == 12

    from aoc2020.day19.d19_lark import MonsterMessages as MonsterMessagesLark

    assert MonsterMessagesLark("./python/aoc2020/day19/sample1.txt").count_matching_simple() == 2
    assert MonsterMessagesLark("./python/aoc2020/day19/sample2.txt").count_matching_simple() == 3
    assert MonsterMessagesLark("./python/aoc2020/day19/sample2.txt").count_matching_looped() == 12


def test_day19(private_aoc):
    from aoc2020.day19.d19 import MonsterMessages

    test = MonsterMessages(private_aoc.input_file)
    assert test.count_matching_simple() == private_aoc.answer(1)
    assert test.count_matching_looped() == private_aoc.answer(2)

    from aoc2020.day19.d19_lark import MonsterMessages as MonsterMessagesLark

    test = MonsterMessagesLark(private_aoc.input_file)
    assert test.count_matching_simple() == private_aoc.answer(1)
    assert test.count_matching_looped() == private_aoc.answer(2)


def test_day20_samples():
    from aoc2020.day20.d20 import JurassicJigsaw

    test = JurassicJigsaw("./python/aoc2020/day20/sample1.txt")
    assert test.find_corner_ids() == 20899048083289
    assert test.habitats_water_roughness() == 273


def test_day20(private_aoc):
    from aoc2020.day20.d20 import JurassicJigsaw

    test = JurassicJigsaw(private_aoc.input_file)
    assert test.find_corner_ids() == private_aoc.answer(1)
    assert test.habitats_water_roughness() == private_aoc.answer(2)


def test_day21_samples():
    from aoc2020.day21.d21 import AllergenAssessment

    test = AllergenAssessment("./python/aoc2020/day21/sample1.txt")
    assert test.no_allergen_ingredient_count() == 5
    assert test.canonical_dangerous_ingredient_list() == "mxmxvkd,sqjhc,fvjkl"


def test_day21(private_aoc):
    from aoc2020.day21.d21 import AllergenAssessment

    test = AllergenAssessment(private_aoc.input_file)
    assert test.no_allergen_ingredient_count() == private_aoc.answer(1)
    assert (
        test.canonical_dangerous_ingredient_list()
        == private_aoc.answer(2)
    )


def test_day22_samples():
    from aoc2020.day22.d22 import CrabCombat

    test = CrabCombat("./python/aoc2020/day22/sample1.txt")
    assert test.result_of_combat() == 306
    assert test.result_of_combat(recursive=True) == 291


def test_day22(private_aoc):
    from aoc2020.day22.d22 import CrabCombat

    test = CrabCombat(private_aoc.input_file)
    assert test.result_of_combat() == private_aoc.answer(1)
    assert test.result_of_combat(recursive=True) == private_aoc.answer(2)


def test_day23_samples():
    from aoc2020.day23.d23 import CrabCups

    test = CrabCups("./python/aoc2020/day23/sample1.txt")
    assert test.crab_mix_simple(10) == 92658374
    assert test.crab_mix_simple() == 67384529
    assert test.crab_mix_many() == 149245887792


def test_day23(private_aoc):
    from aoc2020.day23.d23 import CrabCups

    test = CrabCups(private_aoc.input_file)
    assert test.crab_mix_simple() == private_aoc.answer(1)
    assert test.crab_mix_many() == private_aoc.answer(2)


def test_day24_samples():
    from aoc2020.day24.d24 import LobbyLayout

    test = LobbyLayout("./python/aoc2020/day24/sample1.txt")
    assert test.black_count_after_instructions() == 10
    assert test.black_count_after_100_days() == 2208


def test_day24(private_aoc):
    from aoc2020.day24.d24 import LobbyLayout

    test = LobbyLayout(private_aoc.input_file)
    assert test.black_count_after_instructions() == private_aoc.answer(1)
    assert test.black_count_after_100_days() == private_aoc.answer(2)


def test_day25_samples():
    from aoc2020.day25.d25 import ComboBreaker

    test = ComboBreaker("./python/aoc2020/day25/sample1.txt")
    assert test.encryption_key() == 14897079


def test_day25(private_aoc):
    from aoc2020.day25.d25 import ComboBreaker

    test = ComboBreaker(private_aoc.input_file)
    assert test.encryption_key() == private_aoc.answer(1)
