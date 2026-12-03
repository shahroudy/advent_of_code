def test_day01_samples():
    from aoc2018.day01.d01 import ChronalCalibration

    test = ChronalCalibration("./python/aoc2018/day01/sample1.txt")
    assert test.resulting_frequency() == 3
    assert test.first_repeated_frequency() == 2


def test_day01(private_aoc):
    from aoc2018.day01.d01 import ChronalCalibration

    puzzle = ChronalCalibration(private_aoc.input_file)
    assert puzzle.resulting_frequency() == private_aoc.answer(1)
    assert puzzle.first_repeated_frequency() == private_aoc.answer(2)


def test_day02_samples():
    from aoc2018.day02.d02 import InventoryManagementSystem

    test = InventoryManagementSystem("./python/aoc2018/day02/sample1.txt")
    assert test.checksum() == 12
    test = InventoryManagementSystem("./python/aoc2018/day02/sample2.txt")
    assert test.common_letters() == "fgij"


def test_day02(private_aoc):
    from aoc2018.day02.d02 import InventoryManagementSystem

    puzzle = InventoryManagementSystem(private_aoc.input_file)
    assert puzzle.checksum() == private_aoc.answer(1)
    assert puzzle.common_letters() == private_aoc.answer(2)


def test_day03_samples():
    from aoc2018.day03.d03 import NoMatterHowYouSliceIt

    test = NoMatterHowYouSliceIt("./python/aoc2018/day03/sample1.txt")
    assert test.overlapping_area() == 4
    assert test.non_overlapping_claim_id() == 3


def test_day03(private_aoc):
    from aoc2018.day03.d03 import NoMatterHowYouSliceIt

    puzzle = NoMatterHowYouSliceIt(private_aoc.input_file)
    assert puzzle.overlapping_area() == private_aoc.answer(1)
    assert puzzle.non_overlapping_claim_id() == private_aoc.answer(2)


def test_day04_samples():
    from aoc2018.day04.d04 import ReposeRecord

    test = ReposeRecord("./python/aoc2018/day04/sample1.txt")
    assert test.sleeping_guard_strategy1() == 240
    assert test.sleeping_guard_strategy2() == 4455


def test_day04(private_aoc):
    from aoc2018.day04.d04 import ReposeRecord

    puzzle = ReposeRecord(private_aoc.input_file)
    assert puzzle.sleeping_guard_strategy1() == private_aoc.answer(1)
    assert puzzle.sleeping_guard_strategy2() == private_aoc.answer(2)


def test_day05_samples():
    from python.aoc2018.day05.d05 import AlchemicalReduction

    test = AlchemicalReduction("./python/aoc2018/day05/sample1.txt")
    assert test.size_after_reactions() == 10
    assert test.shortest_possible_polymer() == 4


def test_day05(private_aoc):
    from python.aoc2018.day05.d05 import AlchemicalReduction

    puzzle = AlchemicalReduction(private_aoc.input_file)
    assert puzzle.size_after_reactions() == private_aoc.answer(1)
    assert puzzle.shortest_possible_polymer() == private_aoc.answer(2)


def test_day06_samples():
    from aoc2018.day06.d06 import ChronalCoordinates

    test = ChronalCoordinates("./python/aoc2018/day06/sample1.txt")
    assert test.size_of_largest_area() == 17
    assert test.area_of_the_region(32) == 16


def test_day06(private_aoc):
    from aoc2018.day06.d06 import ChronalCoordinates

    puzzle = ChronalCoordinates(private_aoc.input_file)
    assert puzzle.size_of_largest_area() == private_aoc.answer(1)
    assert puzzle.area_of_the_region() == private_aoc.answer(2)


def test_day07_samples():
    from aoc2018.day07.d07 import TheSumOfItsParts

    test = TheSumOfItsParts("./python/aoc2018/day07/sample1.txt")
    assert test.simple_order() == "CABDFE"
    assert test.multi_worker_completion_time(2, 0) == 15


def test_day07(private_aoc):
    from aoc2018.day07.d07 import TheSumOfItsParts

    puzzle = TheSumOfItsParts(private_aoc.input_file)
    assert puzzle.simple_order() == private_aoc.answer(1)
    assert puzzle.multi_worker_completion_time() == private_aoc.answer(2)


def test_day08_samples():
    from python.aoc2018.day08.d08 import MemoryManeuver

    test = MemoryManeuver("./python/aoc2018/day08/sample1.txt")
    assert test.metadata_sum == 138
    assert test.root_value == 66


def test_day08(private_aoc):
    from python.aoc2018.day08.d08 import MemoryManeuver

    puzzle = MemoryManeuver(private_aoc.input_file)
    assert puzzle.metadata_sum == private_aoc.answer(1)
    assert puzzle.root_value == private_aoc.answer(2)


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


def test_day09(private_aoc):
    from python.aoc2018.day09.d09 import MarbleMania

    puzzle = MarbleMania(private_aoc.input_file)
    assert puzzle.winning_score() == private_aoc.answer(1)
    assert puzzle.winning_score(last_marble_factor=100) == private_aoc.answer(2)


def test_day10_samples():
    from textwrap import dedent

    from aoc2018.day10.d10 import TheStarsAlign

    test = TheStarsAlign("./python/aoc2018/day10/sample1.txt")
    assert test.align_stars() == dedent("""\
        #...#..###
        #...#...#.
        #...#...#.
        #####...#.
        #...#...#.
        #...#...#.
        #...#...#.
        #...#..###""")
    assert test.iterations == 3


def test_day10(private_aoc):
    from aoc2018.day10.d10 import TheStarsAlign

    puzzle = TheStarsAlign(private_aoc.input_file)
    assert puzzle.align_stars() == "\n".join(private_aoc.answer(1))
    assert puzzle.iterations == private_aoc.answer(2)


def test_day13_samples():
    from aoc2018.day13.d13 import MineCartMadness

    test = MineCartMadness("./python/aoc2018/day13/sample1.txt")
    assert test.first_crash == (7, 3)
    test = MineCartMadness("./python/aoc2018/day13/sample2.txt")
    assert test.last_cart == (6, 4)


def test_day13(private_aoc):
    from aoc2018.day13.d13 import MineCartMadness

    test = MineCartMadness(private_aoc.input_file)
    assert test.first_crash == tuple(private_aoc.answer(1))
    assert test.last_cart == tuple(private_aoc.answer(2))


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


def test_day14(private_aoc):
    from aoc2018.day14.d14 import ChocolateCharts

    puzzle = ChocolateCharts()
    assert puzzle.calc1(int(private_aoc.input_text)) == private_aoc.answer(1)
    assert puzzle.calc2(private_aoc.input_text) == private_aoc.answer(2)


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


def test_day15(private_aoc):
    from aoc2018.day15.d15 import BeverageBandits

    puzzle = BeverageBandits(private_aoc.input_file)
    assert puzzle.run_battle() == private_aoc.answer(1)
    assert puzzle.run_flawless_battle_with_minimum_attack_power() == private_aoc.answer(2)


def test_day16(private_aoc):
    from aoc2018.day16.d16 import ChronalClassification

    puzzle = ChronalClassification(private_aoc.input_file)
    assert puzzle.find_matches() == private_aoc.answer(1)
    assert puzzle.run_opcode_program() == private_aoc.answer(2)


def test_day17_samples():
    from aoc2018.day17.d17 import ReservoirResearch

    test = ReservoirResearch("./python/aoc2018/day17/sample1.txt")
    assert test.water_reached_count() == 57
    assert test.remaining_water_count() == 29
    test = ReservoirResearch("./python/aoc2018/day17/sample2.txt")
    assert test.water_reached_count() == 96
    assert test.remaining_water_count() == 65


def test_day17(private_aoc):
    from aoc2018.day17.d17 import ReservoirResearch

    puzzle = ReservoirResearch(private_aoc.input_file)
    assert puzzle.water_reached_count() == private_aoc.answer(1)
    assert puzzle.remaining_water_count() == private_aoc.answer(2)


def test_day18_samples():
    from aoc2018.day18.d18 import SettlersOfTheNorthPole

    test = SettlersOfTheNorthPole("./python/aoc2018/day18/sample1.txt")
    assert test.simulate() == 1147


def test_day18(private_aoc):
    from aoc2018.day18.d18 import SettlersOfTheNorthPole

    puzzle = SettlersOfTheNorthPole(private_aoc.input_file)
    assert puzzle.simulate() == private_aoc.answer(1)
    assert puzzle.simulate(minutes=1000000000) == private_aoc.answer(2)


def test_day19_samples():
    from aoc2018.day19.d19 import GoWithTheFlow

    test = GoWithTheFlow("./python/aoc2018/day19/sample1.txt")
    assert test.run_background_process() == 6


def test_day19(private_aoc):
    from aoc2018.day19.d19 import GoWithTheFlow

    puzzle = GoWithTheFlow(private_aoc.input_file)
    assert puzzle.run_background_process() == private_aoc.answer(1)
    assert puzzle.set_reg_0_and_run_background_process() == private_aoc.answer(2)


def test_day20_samples():
    from aoc2018.day20.d20 import ARegularMap

    assert ARegularMap("./python/aoc2018/day20/sample1.txt").calc1 == 3
    assert ARegularMap("./python/aoc2018/day20/sample2.txt").calc1 == 10
    assert ARegularMap("./python/aoc2018/day20/sample3.txt").calc1 == 18
    assert ARegularMap("./python/aoc2018/day20/sample4.txt").calc1 == 23
    assert ARegularMap("./python/aoc2018/day20/sample5.txt").calc1 == 31


def test_day20(private_aoc):
    from aoc2018.day20.d20 import ARegularMap

    puzzle = ARegularMap(private_aoc.input_file)
    assert puzzle.calc1 == private_aoc.answer(1)
    assert puzzle.calc2 == private_aoc.answer(2)


def test_day21(private_aoc):
    from aoc2018.day21.d21 import ChronalConversion

    puzzle = ChronalConversion(private_aoc.input_file)
    assert (
        puzzle.register_0_value_for_fewest_instructions_executed_before_halt()
        == private_aoc.answer(1)
    )
    assert (
        puzzle.register_0_value_for_maximum_instructions_executed_before_repeating()
        == private_aoc.answer(2)
    )


def test_day22_samples():
    from aoc2018.day22.d22 import ModeMaze

    assert ModeMaze("./python/aoc2018/day22/sample1.txt").total_risk_level() == 114
    assert ModeMaze("./python/aoc2018/day22/sample1.txt").fastest_way_to_reach_the_target() == 45


def test_day22_dijkstra_samples():
    from aoc2018.day22.d22_dijkstra import ModeMaze

    assert ModeMaze("./python/aoc2018/day22/sample1.txt").total_risk_level() == 114
    assert ModeMaze("./python/aoc2018/day22/sample1.txt").fastest_way_to_reach_the_target() == 45


def test_day22(private_aoc):
    from aoc2018.day22.d22 import ModeMaze

    puzzle = ModeMaze(private_aoc.input_file)

    assert puzzle.total_risk_level() == private_aoc.answer(1)
    assert puzzle.fastest_way_to_reach_the_target() == private_aoc.answer(2)


def test_day22_dijkstra(private_aoc):
    from aoc2018.day22.d22_dijkstra import ModeMaze as ModeMazeDijkstra

    puzzle = ModeMazeDijkstra(private_aoc.input_file)

    assert puzzle.total_risk_level() == private_aoc.answer(1)
    assert puzzle.fastest_way_to_reach_the_target() == private_aoc.answer(2)


def test_day23_samples():
    from aoc2018.day23.d23 import ExperimentalEmergencyTeleportation

    test = ExperimentalEmergencyTeleportation("./python/aoc2018/day23/sample1.txt")
    assert test.nanobots_in_range_of_strongest() == 7
    test = ExperimentalEmergencyTeleportation("./python/aoc2018/day23/sample2.txt")
    assert test.in_range_of_max_nanobots() == 36


def test_day23(private_aoc):
    from aoc2018.day23.d23 import ExperimentalEmergencyTeleportation

    puzzle = ExperimentalEmergencyTeleportation(private_aoc.input_file)

    assert puzzle.nanobots_in_range_of_strongest() == private_aoc.answer(1)
    assert puzzle.in_range_of_max_nanobots() == private_aoc.answer(2)


def test_day24_samples():
    from aoc2018.day24.d24 import ImmuneSystemSimulator20XX

    test = ImmuneSystemSimulator20XX("./python/aoc2018/day24/sample1.txt")
    assert test.unit_count_of_winner() == 5216
    assert test.unit_count_with_min_boost() == 51


def test_day24(private_aoc):
    from aoc2018.day24.d24 import ImmuneSystemSimulator20XX

    puzzle = ImmuneSystemSimulator20XX(private_aoc.input_file)

    assert puzzle.unit_count_of_winner() == private_aoc.answer(1)
    assert puzzle.unit_count_with_min_boost() == private_aoc.answer(2)


def test_day25_samples():
    from aoc2018.day25.d25 import FourDimensionalAdventure

    assert FourDimensionalAdventure("./python/aoc2018/day25/sample1.txt").constellations() == 2
    assert FourDimensionalAdventure("./python/aoc2018/day25/sample2.txt").constellations() == 4
    assert FourDimensionalAdventure("./python/aoc2018/day25/sample3.txt").constellations() == 3
    assert FourDimensionalAdventure("./python/aoc2018/day25/sample4.txt").constellations() == 8
    assert FourDimensionalAdventure("./python/aoc2018/day25/sample5.txt").constellations() == 1
