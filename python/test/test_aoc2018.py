import os

input_folder = os.environ.get("aoc_inputs")


def test_day01_samples():
    from aoc2018.day01.d01 import ChronalCalibration

    test = ChronalCalibration("./python/aoc2018/day01/sample1.txt")
    assert test.resulting_frequency() == 3
    assert test.first_repeated_frequency() == 2


def test_day01():
    from aoc2018.day01.d01 import ChronalCalibration

    puzzle = ChronalCalibration(f"{input_folder}/aoc2018_day01.txt")
    assert puzzle.resulting_frequency() == 430
    assert puzzle.first_repeated_frequency() == 462


def test_day02_samples():
    from aoc2018.day02.d02 import InventoryManagementSystem

    test = InventoryManagementSystem("./python/aoc2018/day02/sample1.txt")
    assert test.checksum() == 12
    test = InventoryManagementSystem("./python/aoc2018/day02/sample2.txt")
    assert test.common_letters() == "fgij"


def test_day02():
    from aoc2018.day02.d02 import InventoryManagementSystem

    puzzle = InventoryManagementSystem(f"{input_folder}/aoc2018_day02.txt")
    assert puzzle.checksum() == 6000
    assert puzzle.common_letters() == "pbykrmjmizwhxlqnasfgtycdv"


def test_day03_samples():
    from aoc2018.day03.d03 import NoMatterHowYouSliceIt

    test = NoMatterHowYouSliceIt("./python/aoc2018/day03/sample1.txt")
    assert test.overlapping_area() == 4
    assert test.non_overlapping_claim_id() == 3


def test_day03():
    from aoc2018.day03.d03 import NoMatterHowYouSliceIt

    puzzle = NoMatterHowYouSliceIt(f"{input_folder}/aoc2018_day03.txt")
    assert puzzle.overlapping_area() == 113716
    assert puzzle.non_overlapping_claim_id() == 742


def test_day04_samples():
    from aoc2018.day04.d04 import ReposeRecord

    test = ReposeRecord("./python/aoc2018/day04/sample1.txt")
    assert test.sleeping_guard_strategy1() == 240
    assert test.sleeping_guard_strategy2() == 4455


def test_day04():
    from aoc2018.day04.d04 import ReposeRecord

    puzzle = ReposeRecord(f"{input_folder}/aoc2018_day04.txt")
    assert puzzle.sleeping_guard_strategy1() == 12169
    assert puzzle.sleeping_guard_strategy2() == 16164


def test_day05_samples():
    from python.aoc2018.day05.d05 import AlchemicalReduction

    test = AlchemicalReduction("./python/aoc2018/day05/sample1.txt")
    assert test.size_after_reactions() == 10
    assert test.shortest_possible_polymer() == 4


def test_day05():
    from python.aoc2018.day05.d05 import AlchemicalReduction

    puzzle = AlchemicalReduction(f"{input_folder}/aoc2018_day05.txt")
    assert puzzle.size_after_reactions() == 10878
    assert puzzle.shortest_possible_polymer() == 6874


def test_day06_samples():
    from aoc2018.day06.d06 import ChronalCoordinates

    test = ChronalCoordinates("./python/aoc2018/day06/sample1.txt")
    assert test.size_of_largest_area() == 17
    assert test.area_of_the_region(32) == 16


def test_day06():
    from aoc2018.day06.d06 import ChronalCoordinates

    puzzle = ChronalCoordinates(f"{input_folder}/aoc2018_day06.txt")
    assert puzzle.size_of_largest_area() == 2917
    assert puzzle.area_of_the_region() == 44202


def test_day07_samples():
    from aoc2018.day07.d07 import TheSumOfItsParts

    test = TheSumOfItsParts("./python/aoc2018/day07/sample1.txt")
    assert test.simple_order() == "CABDFE"
    assert test.multi_worker_completion_time(2, 0) == 15


def test_day07():
    from aoc2018.day07.d07 import TheSumOfItsParts

    puzzle = TheSumOfItsParts(f"{input_folder}/aoc2018_day07.txt")
    assert puzzle.simple_order() == "AHJDBEMNFQUPVXGCTYLWZKSROI"
    assert puzzle.multi_worker_completion_time() == 1031


def test_day08_samples():
    from python.aoc2018.day08.d08 import MemoryManeuver

    test = MemoryManeuver("./python/aoc2018/day08/sample1.txt")
    assert test.metadata_sum == 138
    assert test.root_value == 66


def test_day08():
    from python.aoc2018.day08.d08 import MemoryManeuver

    puzzle = MemoryManeuver(f"{input_folder}/aoc2018_day08.txt")
    assert puzzle.metadata_sum == 42768
    assert puzzle.root_value == 34348


def test_day09_samples():
    from python.aoc2018.day09.d09 import MarbleMania

    test = MarbleMania("./python/aoc2018/day09/sample1.txt")
    assert test.winning_score() == 32
    test = MarbleMania("./python/aoc2018/day09/sample2.txt")
    assert test.winning_score() == 8317
    test = MarbleMania("./python/aoc2018/day09/sample3.txt")
    assert test.winning_score() == 146373
    test = MarbleMania("./python/aoc2018/day09/sample4.txt")
    assert test.winning_score() == 2764
    test = MarbleMania("./python/aoc2018/day09/sample5.txt")
    assert test.winning_score() == 54718
    test = MarbleMania("./python/aoc2018/day09/sample6.txt")
    assert test.winning_score() == 37305


def test_day09():
    from python.aoc2018.day09.d09 import MarbleMania

    puzzle = MarbleMania(f"{input_folder}/aoc2018_day09.txt")
    assert puzzle.winning_score() == 398371
    assert puzzle.winning_score(last_marble_factor=100) == 3212830280


def test_day13_samples():
    from aoc2018.day13.d13 import MineCartMadness

    test = MineCartMadness("./python/aoc2018/day13/sample1.txt")
    assert test.first_crash == (7, 3)
    test = MineCartMadness("./python/aoc2018/day13/sample2.txt")
    assert test.last_cart == (6, 4)


def test_day13():
    from aoc2018.day13.d13 import MineCartMadness

    test = MineCartMadness(f"{input_folder}/aoc2018_day13.txt")
    assert test.first_crash == (58, 93)
    assert test.last_cart == (91, 72)


def test_day14_samples():
    from aoc2018.day14.d14 import ChocolateCharts

    test = ChocolateCharts()
    assert test.calc1(9) == "5158916779"
    assert test.calc1(5) == "0124515891"
    assert test.calc1(18) == "9251071085"
    assert test.calc1(2018) == "5941429882"
    assert test.calc2("51589") == 9
    assert test.calc2("01245") == 5
    assert test.calc2("92510") == 18
    assert test.calc2("59414") == 2018


def test_day14():
    from aoc2018.day14.d14 import ChocolateCharts

    puzzle = ChocolateCharts()
    assert puzzle.calc1(165061) == "5992684592"
    assert puzzle.calc2("165061") == 20181148


def test_day15_samples():
    from aoc2018.day15.d15 import BeverageBandits

    test = BeverageBandits("./python/aoc2018/day15/sample1.txt")
    assert test.run_battle() == 27730
    assert test.run_flawless_battle_with_minimum_attack_power() == 4988
    test = BeverageBandits("./python/aoc2018/day15/sample2.txt")
    assert test.run_battle() == 36334
    test = BeverageBandits("./python/aoc2018/day15/sample3.txt")
    assert test.run_battle() == 39514
    assert test.run_flawless_battle_with_minimum_attack_power() == 31284
    test = BeverageBandits("./python/aoc2018/day15/sample4.txt")
    assert test.run_battle() == 27755
    assert test.run_flawless_battle_with_minimum_attack_power() == 3478
    test = BeverageBandits("./python/aoc2018/day15/sample5.txt")
    assert test.run_battle() == 28944
    assert test.run_flawless_battle_with_minimum_attack_power() == 6474
    test = BeverageBandits("./python/aoc2018/day15/sample6.txt")
    assert test.run_battle() == 18740
    assert test.run_flawless_battle_with_minimum_attack_power() == 1140


def test_day15():
    from aoc2018.day15.d15 import BeverageBandits

    puzzle = BeverageBandits(f"{input_folder}/aoc2018_day15.txt")
    assert puzzle.run_battle() == 228730
    assert puzzle.run_flawless_battle_with_minimum_attack_power() == 33621


def test_day16():
    from aoc2018.day16.d16 import ChronalClassification

    puzzle = ChronalClassification(f"{input_folder}/aoc2018_day16.txt")
    assert puzzle.find_matches() == 500
    assert puzzle.run_opcode_program() == 533


def test_day17_samples():
    from aoc2018.day17.d17 import ReservoirResearch

    test = ReservoirResearch("./python/aoc2018/day17/sample1.txt")
    assert test.water_reached_count() == 57
    assert test.remaining_water_count() == 29
    test = ReservoirResearch("./python/aoc2018/day17/sample2.txt")
    assert test.water_reached_count() == 96
    assert test.remaining_water_count() == 65


def test_day17():
    from aoc2018.day17.d17 import ReservoirResearch

    puzzle = ReservoirResearch(f"{input_folder}/aoc2018_day17.txt")
    assert puzzle.water_reached_count() == 34541
    assert puzzle.remaining_water_count() == 28000


def test_day18_samples():
    from aoc2018.day18.d18 import SettlersOfTheNorthPole

    test = SettlersOfTheNorthPole("./python/aoc2018/day18/sample1.txt")
    assert test.simulate() == 1147


def test_day18():
    from aoc2018.day18.d18 import SettlersOfTheNorthPole

    puzzle = SettlersOfTheNorthPole(f"{input_folder}/aoc2018_day18.txt")
    assert puzzle.simulate() == 531417
    assert puzzle.simulate(minutes=1000000000) == 205296


def test_day19_samples():
    from aoc2018.day19.d19 import GoWithTheFlow

    test = GoWithTheFlow("./python/aoc2018/day19/sample1.txt")
    assert test.run_background_process() == 6


def test_day19():
    from aoc2018.day19.d19 import GoWithTheFlow

    puzzle = GoWithTheFlow(f"{input_folder}/aoc2018_day19.txt")
    assert puzzle.run_background_process() == 2072
    assert puzzle.set_reg_0_and_run_background_process() == 27578880


def test_day20_samples():
    from aoc2018.day20.d20 import ARegularMap

    assert ARegularMap("./python/aoc2018/day20/sample1.txt").calc1 == 3
    assert ARegularMap("./python/aoc2018/day20/sample2.txt").calc1 == 10
    assert ARegularMap("./python/aoc2018/day20/sample3.txt").calc1 == 18
    assert ARegularMap("./python/aoc2018/day20/sample4.txt").calc1 == 23
    assert ARegularMap("./python/aoc2018/day20/sample5.txt").calc1 == 31


def test_day20():
    from aoc2018.day20.d20 import ARegularMap

    puzzle = ARegularMap(f"{input_folder}/aoc2018_day20.txt")
    assert puzzle.calc1 == 4025
    assert puzzle.calc2 == 8186


def test_day21():
    from aoc2018.day21.d21 import ChronalConversion

    puzzle = ChronalConversion(f"{input_folder}/aoc2018_day21.txt")
    assert puzzle.register_0_value_for_fewest_instructions_executed_before_halt() == 7224964
    assert puzzle.register_0_value_for_maximum_instructions_executed_before_repeating() == 13813247


def test_day22_samples():
    from aoc2018.day22.d22 import ModeMaze

    assert ModeMaze("./python/aoc2018/day22/sample1.txt").total_risk_level() == 114
    assert ModeMaze("./python/aoc2018/day22/sample1.txt").fastest_way_to_reach_the_target() == 45


def test_day22_dijkstra_samples():
    from aoc2018.day22.d22_dijkstra import ModeMaze

    assert ModeMaze("./python/aoc2018/day22/sample1.txt").total_risk_level() == 114
    assert ModeMaze("./python/aoc2018/day22/sample1.txt").fastest_way_to_reach_the_target() == 45


def test_day22():
    from aoc2018.day22.d22 import ModeMaze

    puzzle = ModeMaze(f"{input_folder}/aoc2018_day22.txt")

    assert puzzle.total_risk_level() == 11843
    assert puzzle.fastest_way_to_reach_the_target() == 1078


def test_day22_dijkstra():
    from aoc2018.day22.d22_dijkstra import ModeMaze as ModeMazeDijkstra

    puzzle = ModeMazeDijkstra(f"{input_folder}/aoc2018_day22.txt")

    assert puzzle.total_risk_level() == 11843
    assert puzzle.fastest_way_to_reach_the_target() == 1078


def test_day23_samples():
    from aoc2018.day23.d23 import ExperimentalEmergencyTeleportation

    test = ExperimentalEmergencyTeleportation("./python/aoc2018/day23/sample1.txt")
    assert test.nanobots_in_range_of_strongest() == 7
    test = ExperimentalEmergencyTeleportation("./python/aoc2018/day23/sample2.txt")
    assert test.in_range_of_max_nanobots() == 36


def test_day23():
    from aoc2018.day23.d23 import ExperimentalEmergencyTeleportation

    puzzle = ExperimentalEmergencyTeleportation(f"{input_folder}/aoc2018_day23.txt")

    assert puzzle.nanobots_in_range_of_strongest() == 319
    assert puzzle.in_range_of_max_nanobots() == 129293598


def test_day24_samples():
    from aoc2018.day24.d24 import ImmuneSystemSimulator20XX

    test = ImmuneSystemSimulator20XX("./python/aoc2018/day24/sample1.txt")
    assert test.unit_count_of_winner() == 5216
    assert test.unit_count_with_min_boost() == 51


def test_day24():
    from aoc2018.day24.d24 import ImmuneSystemSimulator20XX

    puzzle = ImmuneSystemSimulator20XX(f"{input_folder}/aoc2018_day24.txt")

    assert puzzle.unit_count_of_winner() == 19295
    assert puzzle.unit_count_with_min_boost() == 12084


def test_day25_samples():
    from aoc2018.day25.d25 import FourDimensionalAdventure

    assert FourDimensionalAdventure("./python/aoc2018/day25/sample1.txt").constellations() == 2
    assert FourDimensionalAdventure("./python/aoc2018/day25/sample2.txt").constellations() == 4
    assert FourDimensionalAdventure("./python/aoc2018/day25/sample3.txt").constellations() == 3
    assert FourDimensionalAdventure("./python/aoc2018/day25/sample4.txt").constellations() == 8
    assert FourDimensionalAdventure("./python/aoc2018/day25/sample5.txt").constellations() == 1
