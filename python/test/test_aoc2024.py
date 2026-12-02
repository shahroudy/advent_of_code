def test_day01_samples():
    from aoc2024.day01.d01 import HistorianHysteria

    test = HistorianHysteria("./python/aoc2024/day01/sample1.txt")
    assert test.total_distance() == 11
    assert test.similarity_score() == 31


def test_day01(private_aoc):
    from aoc2024.day01.d01 import HistorianHysteria

    test = HistorianHysteria(private_aoc.input_file)
    assert test.total_distance() == private_aoc.answer(1)
    assert test.similarity_score() == private_aoc.answer(2)


def test_day02_samples():
    from aoc2024.day02.d02 import RedNosedReports

    test = RedNosedReports("./python/aoc2024/day02/sample1.txt")
    assert test.safe_count(0) == 2
    assert test.safe_count(1) == 4


def test_day02(private_aoc):
    from aoc2024.day02.d02 import RedNosedReports

    test = RedNosedReports(private_aoc.input_file)
    assert test.safe_count(0) == private_aoc.answer(1)
    assert test.safe_count(1) == private_aoc.answer(2)


def test_day03_samples():
    from aoc2024.day03.d03 import MullItOver

    test = MullItOver("./python/aoc2024/day03/sample1.txt")
    assert test.sum_of_all_multiplications() == 161
    test = MullItOver("./python/aoc2024/day03/sample2.txt")
    assert test.sum_of_all_multiplications(True) == 48


def test_day03(private_aoc):
    from aoc2024.day03.d03 import MullItOver

    test = MullItOver(private_aoc.input_file)
    assert test.sum_of_all_multiplications() == private_aoc.answer(1)
    assert test.sum_of_all_multiplications(True) == private_aoc.answer(2)


def test_day04_samples():
    from aoc2024.day04.d04 import CeresSearch

    test = CeresSearch("./python/aoc2024/day04/sample1.txt")
    assert test.count_XMAS() == 18
    assert test.count_X_MAS() == 9


def test_day04(private_aoc):
    from aoc2024.day04.d04 import CeresSearch

    test = CeresSearch(private_aoc.input_file)
    assert test.count_XMAS() == private_aoc.answer(1)
    assert test.count_X_MAS() == private_aoc.answer(2)


def test_day05_samples():
    from aoc2024.day05.d05 import PrintQueue

    test = PrintQueue("./python/aoc2024/day05/sample1.txt")
    assert test.not_changed_medians_sum == 143
    assert test.changed_medians_sum == 123


def test_day05(private_aoc):
    from aoc2024.day05.d05 import PrintQueue

    test = PrintQueue(private_aoc.input_file)
    assert test.not_changed_medians_sum == private_aoc.answer(1)
    assert test.changed_medians_sum == private_aoc.answer(2)


def test_day06_samples():
    from aoc2024.day06.d06 import GuardGallivant

    test = GuardGallivant("./python/aoc2024/day06/sample1.txt")
    assert test.number_of_visited_positions() == 41
    assert test.number_of_looping_obstructions() == 6


def test_day06(private_aoc):
    from aoc2024.day06.d06 import GuardGallivant

    test = GuardGallivant(private_aoc.input_file)
    assert test.number_of_visited_positions() == private_aoc.answer(1)
    assert test.number_of_looping_obstructions() == private_aoc.answer(2)


def test_day07_samples():
    from aoc2024.day07.d07 import BridgeRepair

    test = BridgeRepair("./python/aoc2024/day07/sample1.txt")
    assert test.total_calibration(2) == 3749
    assert test.total_calibration(3) == 11387


def test_day07(private_aoc):
    from aoc2024.day07.d07 import BridgeRepair

    test = BridgeRepair(private_aoc.input_file)
    assert test.total_calibration(2) == private_aoc.answer(1)
    assert test.total_calibration(3) == private_aoc.answer(2)


def test_day08_samples():
    from aoc2024.day08.d08 import ResonantCollinearity

    test = ResonantCollinearity("./python/aoc2024/day08/sample1.txt")
    assert test.count_antinode() == 14
    assert test.count_antinode(True) == 34
    test = ResonantCollinearity("./python/aoc2024/day08/sample2.txt")
    assert test.count_antinode(True) == 9


def test_day08(private_aoc):
    from aoc2024.day08.d08 import ResonantCollinearity

    test = ResonantCollinearity(private_aoc.input_file)
    assert test.count_antinode() == private_aoc.answer(1)
    assert test.count_antinode(True) == private_aoc.answer(2)


def test_day09_samples():
    from aoc2024.day09.d09 import DiskFragmenter

    test = DiskFragmenter("./python/aoc2024/day09/sample1.txt")
    assert test.checksum_after_moving_files() == 1928
    assert test.checksum_after_moving_files_in_blocks() == 2858


def test_day09(private_aoc):
    from aoc2024.day09.d09 import DiskFragmenter

    test = DiskFragmenter(private_aoc.input_file)
    assert test.checksum_after_moving_files() == private_aoc.answer(1)
    assert test.checksum_after_moving_files_in_blocks() == private_aoc.answer(2)


def test_day10_samples():
    from aoc2024.day10.d10 import HoofIt

    assert HoofIt("./python/aoc2024/day10/sample1.txt").count_of_all_reachable_targets() == 1
    assert HoofIt("./python/aoc2024/day10/sample2.txt").count_of_all_reachable_targets() == 2
    assert HoofIt("./python/aoc2024/day10/sample3.txt").count_of_all_reachable_targets() == 4
    assert HoofIt("./python/aoc2024/day10/sample4.txt").count_of_all_reachable_targets() == 3
    assert HoofIt("./python/aoc2024/day10/sample5.txt").count_of_all_reachable_targets() == 36

    assert HoofIt("./python/aoc2024/day10/sample6.txt").sum_of_path_counts() == 3
    assert HoofIt("./python/aoc2024/day10/sample7.txt").sum_of_path_counts() == 13
    assert HoofIt("./python/aoc2024/day10/sample8.txt").sum_of_path_counts() == 227
    assert HoofIt("./python/aoc2024/day10/sample9.txt").sum_of_path_counts() == 81


def test_day10(private_aoc):
    from aoc2024.day10.d10 import HoofIt

    puzzle = HoofIt(private_aoc.input_file)

    assert puzzle.count_of_all_reachable_targets() == private_aoc.answer(1)
    assert puzzle.sum_of_path_counts() == private_aoc.answer(2)


def test_day11_samples():
    from aoc2024.day11.d11 import PlutonianPebbles

    assert PlutonianPebbles("./python/aoc2024/day11/sample1.txt").stone_count_after(1) == 3
    assert PlutonianPebbles("./python/aoc2024/day11/sample1.txt").stone_count_after(2) == 4
    assert PlutonianPebbles("./python/aoc2024/day11/sample1.txt").stone_count_after(3) == 5
    assert PlutonianPebbles("./python/aoc2024/day11/sample1.txt").stone_count_after(4) == 9
    assert PlutonianPebbles("./python/aoc2024/day11/sample1.txt").stone_count_after(5) == 13
    assert PlutonianPebbles("./python/aoc2024/day11/sample1.txt").stone_count_after(6) == 22
    assert PlutonianPebbles("./python/aoc2024/day11/sample1.txt").stone_count_after(25) == 55312


def test_day11(private_aoc):
    from aoc2024.day11.d11 import PlutonianPebbles

    data = private_aoc.input_file

    assert PlutonianPebbles(data).stone_count_after(25) == private_aoc.answer(1)
    assert PlutonianPebbles(data).stone_count_after(75) == private_aoc.answer(2)


def test_day12_samples():
    from aoc2024.day12.d12 import GardenGroups

    assert GardenGroups("./python/aoc2024/day12/sample1.txt").total_price() == 140
    assert GardenGroups("./python/aoc2024/day12/sample2.txt").total_price() == 772
    assert GardenGroups("./python/aoc2024/day12/sample3.txt").total_price() == 1930

    assert GardenGroups("./python/aoc2024/day12/sample1.txt").total_price_discounted() == 80
    assert GardenGroups("./python/aoc2024/day12/sample2.txt").total_price_discounted() == 436
    assert GardenGroups("./python/aoc2024/day12/sample3.txt").total_price_discounted() == 1206
    assert GardenGroups("./python/aoc2024/day12/sample4.txt").total_price_discounted() == 368


def test_day12(private_aoc):
    from aoc2024.day12.d12 import GardenGroups

    data = private_aoc.input_file

    assert GardenGroups(data).total_price() == private_aoc.answer(1)
    assert GardenGroups(data).total_price_discounted() == private_aoc.answer(2)


def test_day13_samples():
    from aoc2024.day13.d13 import ClawContraption

    assert ClawContraption("./python/aoc2024/day13/sample1.txt").min_tokens_for_most_win() == 480


def test_day13(private_aoc):
    from aoc2024.day13.d13 import ClawContraption

    data = private_aoc.input_file

    assert ClawContraption(data).min_tokens_for_most_win() == private_aoc.answer(1)
    assert ClawContraption(data).min_tokens_for_most_win(10000000000000) == private_aoc.answer(2)


def test_day14_samples():
    from aoc2024.day14.d14 import RestroomRedoubt

    test = RestroomRedoubt("./python/aoc2024/day14/sample1.txt", cols=11, rows=7)
    assert test.safety_factor() == 12


def test_day14(private_aoc):
    from aoc2024.day14.d14 import RestroomRedoubt

    data = private_aoc.input_file
    puzzle = RestroomRedoubt(data, cols=101, rows=103)
    assert puzzle.safety_factor() == private_aoc.answer(1)
    assert puzzle.time_to_display_easter_egg(display=False) == private_aoc.answer(2)


def test_day15_samples():
    from aoc2024.day15.d15 import WarehouseWoes

    test = WarehouseWoes("./python/aoc2024/day15/sample1.txt")
    assert test.move_boxes() == 2028
    test = WarehouseWoes("./python/aoc2024/day15/sample2.txt")
    assert test.move_boxes() == 10092
    assert test.move_boxes(is_second_warehouse=True) == 9021


def test_day15(private_aoc):
    from aoc2024.day15.d15 import WarehouseWoes

    data = private_aoc.input_file

    assert WarehouseWoes(data).move_boxes() == private_aoc.answer(1)
    assert WarehouseWoes(data).move_boxes(is_second_warehouse=True) == private_aoc.answer(2)


def test_day16_samples():
    from aoc2024.day16.d16 import ReindeerMaze

    test = ReindeerMaze("./python/aoc2024/day16/sample1.txt")
    assert test.lowest_score == 7036
    assert test.best_paths_tile_count == 45
    test = ReindeerMaze("./python/aoc2024/day16/sample2.txt")
    assert test.lowest_score == 11048
    assert test.best_paths_tile_count == 64


def test_day16(private_aoc):
    from aoc2024.day16.d16 import ReindeerMaze

    data = private_aoc.input_file
    puzzle = ReindeerMaze(data)
    assert puzzle.lowest_score == private_aoc.answer(1)
    assert puzzle.best_paths_tile_count == private_aoc.answer(2)


def test_day17_samples():
    from aoc2024.day17.d17 import ChronospatialComputer

    test = ChronospatialComputer("./python/aoc2024/day17/sample1.txt")
    assert test.run_the_program() == "4,6,3,5,6,3,5,2,1,0"


def test_day17(private_aoc):
    from aoc2024.day17.d17 import ChronospatialComputer

    data = private_aoc.input_file
    puzzle = ChronospatialComputer(data)

    assert puzzle.run_the_program() == private_aoc.answer(1)
    assert puzzle.find_min_A_to_output_the_same_program() == private_aoc.answer(2)


def test_day18_samples():
    from aoc2024.day18.d18 import RAMRun

    assert RAMRun("./python/aoc2024/day18/sample1.txt", 6).min_steps_to_reach_goal(12) == 22
    assert RAMRun("./python/aoc2024/day18/sample1.txt", 6).first_blocking_byte(12) == "6,1"


def test_day18(private_aoc):
    from aoc2024.day18.d18 import RAMRun

    data = private_aoc.input_file

    assert RAMRun(data, 70).min_steps_to_reach_goal(1024) == private_aoc.answer(1)
    assert RAMRun(data, 70).first_blocking_byte(1024) == private_aoc.answer(2)


def test_day19_samples():
    from aoc2024.day19.d19 import LinenLayout

    test = LinenLayout("./python/aoc2024/day19/sample1.txt")
    assert test.number_of_possible_patters() == 6
    assert test.sum_of_all_possible_ways() == 16


def test_day19(private_aoc):
    from aoc2024.day19.d19 import LinenLayout

    data = private_aoc.input_file

    assert LinenLayout(data).number_of_possible_patters() == private_aoc.answer(1)
    assert LinenLayout(data).sum_of_all_possible_ways() == private_aoc.answer(2)


def test_day20_samples():
    from aoc2024.day20.d20 import RaceCondition

    assert RaceCondition("./python/aoc2024/day20/sample1.txt").cheat_count(2, 1) == 44
    assert RaceCondition("./python/aoc2024/day20/sample1.txt").cheat_count(20, 50) == 285


def test_day20(private_aoc):
    from aoc2024.day20.d20 import RaceCondition

    data = private_aoc.input_file

    puzzle = RaceCondition(data)

    assert puzzle.cheat_count(2, 100) == private_aoc.answer(1)
    assert puzzle.cheat_count(20, 100) == private_aoc.answer(2)


def test_day21_samples():
    from aoc2024.day21.d21 import KeypadConundrum

    assert KeypadConundrum("./python/aoc2024/day21/sample1.txt").sum_of_complexities(2) == 68 * 29
    assert KeypadConundrum("./python/aoc2024/day21/sample2.txt").sum_of_complexities(2) == 60 * 980
    assert KeypadConundrum("./python/aoc2024/day21/sample3.txt").sum_of_complexities(2) == 68 * 179
    assert KeypadConundrum("./python/aoc2024/day21/sample4.txt").sum_of_complexities(2) == 64 * 456
    assert KeypadConundrum("./python/aoc2024/day21/sample5.txt").sum_of_complexities(2) == 64 * 379
    assert KeypadConundrum("./python/aoc2024/day21/sample6.txt").sum_of_complexities(2) == 126384


def test_day21(private_aoc):
    from aoc2024.day21.d21 import KeypadConundrum

    data = private_aoc.input_file

    assert KeypadConundrum(data).sum_of_complexities(2) == private_aoc.answer(1)
    assert KeypadConundrum(data).sum_of_complexities(25) == private_aoc.answer(2)


def test_day22_samples():
    from aoc2024.day22.d22 import MonkeyMarket

    assert MonkeyMarket("./python/aoc2024/day22/sample1.txt").sum_of_final_secrets == 37327623
    assert MonkeyMarket("./python/aoc2024/day22/sample2.txt").most_bananas == 23


def test_day22(private_aoc):
    from aoc2024.day22.d22 import MonkeyMarket

    data = private_aoc.input_file

    puzzle = MonkeyMarket(data)

    assert puzzle.sum_of_final_secrets == private_aoc.answer(1)
    assert puzzle.most_bananas == private_aoc.answer(2)


def test_day23_samples():
    from aoc2024.day23.d23 import LANParty

    assert LANParty("./python/aoc2024/day23/sample1.txt").triple_count_with_t() == 7
    assert LANParty("./python/aoc2024/day23/sample1.txt").password() == "co,de,ka,ta"


def test_day23(private_aoc):
    from aoc2024.day23.d23 import LANParty

    data = private_aoc.input_file

    puzzle = LANParty(data)

    assert puzzle.triple_count_with_t() == private_aoc.answer(1)
    assert puzzle.password() == private_aoc.answer(2)


def test_day24_samples():
    from aoc2024.day24.d24 import CrossedWires

    assert CrossedWires("./python/aoc2024/day24/sample1.txt").generated_output() == 4
    assert CrossedWires("./python/aoc2024/day24/sample2.txt").generated_output() == 2024


def test_day24(private_aoc):
    from aoc2024.day24.d24 import CrossedWires

    data = private_aoc.input_file

    puzzle = CrossedWires(data)

    assert puzzle.generated_output() == private_aoc.answer(1)
    assert puzzle.swapped_wires() == private_aoc.answer(2)


def test_day25_samples():
    from aoc2024.day25.d25 import CodeChronicle

    assert CodeChronicle("./python/aoc2024/day25/sample1.txt").count_fit_pairs() == 3


def test_day25(private_aoc):
    from aoc2024.day25.d25 import CodeChronicle

    data = private_aoc.input_file

    puzzle = CodeChronicle(data)

    assert puzzle.count_fit_pairs() == private_aoc.answer(1)
