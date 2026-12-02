def test_day01_samples():
    from aoc2016.day01.d01 import NoTimeforATaxicab

    test = NoTimeforATaxicab("./python/aoc2016/day01/sample1.txt")
    assert test.distance_of_final_position() == 5
    test = NoTimeforATaxicab("./python/aoc2016/day01/sample2.txt")
    assert test.distance_of_final_position() == 2
    test = NoTimeforATaxicab("./python/aoc2016/day01/sample3.txt")
    assert test.distance_of_final_position() == 12
    test = NoTimeforATaxicab("./python/aoc2016/day01/sample4.txt")
    assert test.distance_of_first_revisited_position() == 4


def test_day01(private_aoc):
    from aoc2016.day01.d01 import NoTimeforATaxicab

    puzzle = NoTimeforATaxicab(private_aoc.input_file)
    assert puzzle.distance_of_final_position() == private_aoc.answer(1)
    assert puzzle.distance_of_first_revisited_position() == private_aoc.answer(2)


def test_day02_samples():
    from aoc2016.day02.d02 import BathroomSecurity

    test = BathroomSecurity("./python/aoc2016/day02/sample1.txt")
    assert test.key_in("./python/aoc2016/day02/keypad1.txt") == "1985"
    assert test.key_in("./python/aoc2016/day02/keypad2.txt") == "5DB3"


def test_day02(private_aoc):
    from aoc2016.day02.d02 import BathroomSecurity

    puzzle = BathroomSecurity(private_aoc.input_file)
    assert puzzle.key_in("./python/aoc2016/day02/keypad1.txt") == private_aoc.answer(1)
    assert puzzle.key_in("./python/aoc2016/day02/keypad2.txt") == private_aoc.answer(2)


def test_day03_samples():
    from aoc2016.day03.d03 import SquaresWithThreeSides

    test = SquaresWithThreeSides("./python/aoc2016/day03/sample1.txt")
    assert test.sum_possible_horizontal() == 2
    assert test.sum_possible_vertical() == 3


def test_day03(private_aoc):
    from aoc2016.day03.d03 import SquaresWithThreeSides

    puzzle = SquaresWithThreeSides(private_aoc.input_file)
    assert puzzle.sum_possible_horizontal() == private_aoc.answer(1)
    assert puzzle.sum_possible_vertical() == private_aoc.answer(2)


def test_day04_samples():
    from aoc2016.day04.d04 import SecurityThroughObscurity

    test = SecurityThroughObscurity("./python/aoc2016/day04/sample1.txt")
    assert test.sum_of_real_sector_ids() == 1514
    assert test.decrypt("qzmt-zixmtkozy-ivhz", 343) == "very encrypted name"


def test_day04(private_aoc):
    from aoc2016.day04.d04 import SecurityThroughObscurity

    puzzle = SecurityThroughObscurity(private_aoc.input_file)
    assert puzzle.sum_of_real_sector_ids() == private_aoc.answer(1)
    assert puzzle.sector_id_of_northpole_storage() == private_aoc.answer(2)


def test_day05_samples():
    from aoc2016.day05.d05 import HowAboutANiceGameOfChess

    test = HowAboutANiceGameOfChess("./python/aoc2016/day05/sample1.txt")
    assert test.first_password == "18f47a30"
    assert test.second_password == "05ace8e3"


def test_day05(private_aoc):
    from aoc2016.day05.d05 import HowAboutANiceGameOfChess

    puzzle = HowAboutANiceGameOfChess(private_aoc.input_file)
    assert puzzle.first_password == private_aoc.answer(1)
    assert puzzle.second_password == private_aoc.answer(2)


def test_day06_samples():
    from aoc2016.day06.d06 import SignalsAndNoise

    test = SignalsAndNoise("./python/aoc2016/day06/sample1.txt")
    assert test.most_common == "easter"
    assert test.least_common == "advent"


def test_day06(private_aoc):
    from aoc2016.day06.d06 import SignalsAndNoise

    puzzle = SignalsAndNoise(private_aoc.input_file)
    assert puzzle.most_common == private_aoc.answer(1)
    assert puzzle.least_common == private_aoc.answer(2)


def test_day07_samples():
    from aoc2016.day07.d07 import InternetProtocolVersion7

    assert InternetProtocolVersion7("./python/aoc2016/day07/sample1.txt").TLS_count() == 2
    assert InternetProtocolVersion7("./python/aoc2016/day07/sample2.txt").SSL_count() == 3


def test_day07(private_aoc):
    from aoc2016.day07.d07 import InternetProtocolVersion7

    puzzle = InternetProtocolVersion7(private_aoc.input_file)
    assert puzzle.TLS_count() == private_aoc.answer(1)
    assert puzzle.SSL_count() == private_aoc.answer(2)


def test_day08_samples():
    from aoc2016.day08.d08 import TwoFactorAuthentication

    test = TwoFactorAuthentication("./python/aoc2016/day08/sample1.txt")
    assert test.lit_led_count() == 6


def test_day08(private_aoc):
    from aoc2016.day08.d08 import TwoFactorAuthentication

    puzzle = TwoFactorAuthentication(private_aoc.input_file)
    assert puzzle.lit_led_count() == private_aoc.answer(1)


def test_day09_samples():
    from aoc2016.day09.d09 import ExplosivesInCyberspace

    test = ExplosivesInCyberspace("./python/aoc2016/day09/sample1.txt")
    assert test.get_length(version=1) == 6
    test = ExplosivesInCyberspace("./python/aoc2016/day09/sample2.txt")
    assert test.get_length(version=1) == 7
    test = ExplosivesInCyberspace("./python/aoc2016/day09/sample3.txt")
    assert test.get_length(version=1) == 9
    assert test.get_length(version=2) == 9
    test = ExplosivesInCyberspace("./python/aoc2016/day09/sample4.txt")
    assert test.get_length(version=1) == 11
    test = ExplosivesInCyberspace("./python/aoc2016/day09/sample5.txt")
    assert test.get_length(version=1) == 6
    test = ExplosivesInCyberspace("./python/aoc2016/day09/sample6.txt")
    assert test.get_length(version=1) == 18
    assert test.get_length(version=2) == 20
    test = ExplosivesInCyberspace("./python/aoc2016/day09/sample7.txt")
    assert test.get_length(version=2) == 241920
    test = ExplosivesInCyberspace("./python/aoc2016/day09/sample8.txt")
    assert test.get_length(version=2) == 445


def test_day09(private_aoc):
    from aoc2016.day09.d09 import ExplosivesInCyberspace

    puzzle = ExplosivesInCyberspace(private_aoc.input_file)
    assert puzzle.get_length(version=1) == private_aoc.answer(1)
    assert puzzle.get_length(version=2) == private_aoc.answer(2)


def test_day10_samples():
    from aoc2016.day10.d10 import BalanceBots

    test = BalanceBots("./python/aoc2016/day10/sample1.txt", {2, 5})
    assert test.searched_bot == 2
    test = BalanceBots("./python/aoc2016/day10/sample1.txt", {2, 3})
    assert test.searched_bot == 1
    test = BalanceBots("./python/aoc2016/day10/sample1.txt", {3, 5})
    assert test.searched_bot == 0


def test_day10(private_aoc):
    from aoc2016.day10.d10 import BalanceBots

    puzzle = BalanceBots(private_aoc.input_file)
    assert puzzle.searched_bot == private_aoc.answer(1)
    assert puzzle.final_output == private_aoc.answer(2)


def test_day11_samples():
    from aoc2016.day11.d11 import RadioisotopeThermoelectricGenerators

    test = RadioisotopeThermoelectricGenerators("./python/aoc2016/day11/sample1.txt")
    assert test.min_number_of_steps() == 11


def test_day11(private_aoc):
    from aoc2016.day11.d11 import RadioisotopeThermoelectricGenerators

    puzzle = RadioisotopeThermoelectricGenerators(private_aoc.input_file)
    assert puzzle.min_number_of_steps() == private_aoc.answer(1)
    assert puzzle.min_number_of_steps_with_extra_parts() == private_aoc.answer(2)


def test_day12_samples():
    from aoc2016.day12.d12 import LeonardosMonorail

    test = LeonardosMonorail("./python/aoc2016/day12/sample1.txt")
    assert test.run_assembunny_code() == 42


def test_day12(private_aoc):
    from aoc2016.day12.d12 import LeonardosMonorail

    puzzle = LeonardosMonorail(private_aoc.input_file)
    assert puzzle.run_assembunny_code() == private_aoc.answer(1)
    assert puzzle.run_assembunny_code(ignition=1) == private_aoc.answer(2)


def test_day13_samples():
    from aoc2016.day13.d13 import AMazeOfTwistyLittleCubicles

    test = AMazeOfTwistyLittleCubicles("./python/aoc2016/day13/sample1.txt")
    assert test.shortest_path_to(7, 4) == 11


def test_day13(private_aoc):
    from aoc2016.day13.d13 import AMazeOfTwistyLittleCubicles

    puzzle = AMazeOfTwistyLittleCubicles(private_aoc.input_file)
    assert puzzle.shortest_path_to(31, 39) == private_aoc.answer(1)
    assert puzzle.locations_reachable_by_50_steps() == private_aoc.answer(2)


def test_day14_samples():
    from aoc2016.day14.d14 import OneTimePad

    test = OneTimePad("./python/aoc2016/day14/sample1.txt")
    assert test.find_64th_key() == 22728
    assert test.find_64th_key(2016) == 22551


def test_day14(private_aoc):
    from aoc2016.day14.d14 import OneTimePad

    puzzle = OneTimePad(private_aoc.input_file)
    assert puzzle.find_64th_key() == private_aoc.answer(1)
    assert puzzle.find_64th_key(2016) == private_aoc.answer(2)


def test_day15_samples():
    from aoc2016.day15.d15 import TimingIsEverything

    test = TimingIsEverything("./python/aoc2016/day15/sample1.txt")
    assert test.fist_capsule_passing_time() == 5


def test_day15(private_aoc):
    from aoc2016.day15.d15 import TimingIsEverything

    puzzle = TimingIsEverything(private_aoc.input_file)
    assert puzzle.fist_capsule_passing_time() == private_aoc.answer(1)
    assert puzzle.fist_capsule_passing_time(extra_disc=True) == private_aoc.answer(2)


def test_day16_samples():
    from aoc2016.day16.d16 import Puzzle

    test = Puzzle("./python/aoc2016/day16/sample1.txt")
    assert test.checksum() == "01100"


def test_day16(private_aoc):
    from aoc2016.day16.d16 import Puzzle

    puzzle = Puzzle(private_aoc.input_file)
    assert puzzle.checksum(disk_len=272) == private_aoc.answer(1)
    assert puzzle.checksum(disk_len=35651584) == private_aoc.answer(2)


def test_day17_samples():
    from aoc2016.day17.d17 import TwoStepsForward

    test = TwoStepsForward("./python/aoc2016/day17/sample1.txt")
    assert test.shortest_path() == "DDRRRD"
    assert test.length_of_longest_path() == 370
    test = TwoStepsForward("./python/aoc2016/day17/sample2.txt")
    assert test.shortest_path() == "DDUDRLRRUDRD"
    assert test.length_of_longest_path() == 492
    test = TwoStepsForward("./python/aoc2016/day17/sample3.txt")
    assert test.shortest_path() == "DRURDRUDDLLDLUURRDULRLDUUDDDRR"
    assert test.length_of_longest_path() == 830


def test_day17(private_aoc):
    from aoc2016.day17.d17 import TwoStepsForward

    puzzle = TwoStepsForward(private_aoc.input_file)
    assert puzzle.shortest_path() == private_aoc.answer(1)
    assert puzzle.length_of_longest_path() == private_aoc.answer(2)


def test_day18_samples():
    from aoc2016.day18.d18 import LikeARogue

    test = LikeARogue("./python/aoc2016/day18/sample1.txt")
    assert test.safe_count(3) == 6
    test = LikeARogue("./python/aoc2016/day18/sample2.txt")
    assert test.safe_count(10) == 38


def test_day18(private_aoc):
    from aoc2016.day18.d18 import LikeARogue

    puzzle = LikeARogue(private_aoc.input_file)
    assert puzzle.safe_count(40) == private_aoc.answer(1)
    assert puzzle.safe_count(400000) == private_aoc.answer(2)


def test_day19_samples():
    from aoc2016.day19.d19 import AnElephantNamedJoseph

    test = AnElephantNamedJoseph(5)
    assert test.who_wins_grab_from_left() == 3
    assert test.who_wins_grab_from_front() == 2
    test = AnElephantNamedJoseph(20)
    assert test.who_wins_grab_from_front() == 13
    test = AnElephantNamedJoseph(100)
    assert test.who_wins_grab_from_front() == 19
    test = AnElephantNamedJoseph(200)
    assert test.who_wins_grab_from_front() == 157
    test = AnElephantNamedJoseph(999)
    assert test.who_wins_grab_from_front() == 270


def test_day19(private_aoc):
    from aoc2016.day19.d19 import AnElephantNamedJoseph

    puzzle = AnElephantNamedJoseph(private_aoc.input_file)
    assert puzzle.who_wins_grab_from_left() == private_aoc.answer(1)
    assert puzzle.who_wins_grab_from_front() == private_aoc.answer(2)


def test_day20_samples():
    from aoc2016.day20.d20 import FirewallRules

    test = FirewallRules("./python/aoc2016/day20/sample1.txt")
    assert test.first_valid == 3


def test_day20(private_aoc):
    from aoc2016.day20.d20 import FirewallRules

    puzzle = FirewallRules(private_aoc.input_file, max_ip=4294967295)
    assert puzzle.first_valid == private_aoc.answer(1)
    assert puzzle.valid_count == private_aoc.answer(2)


def test_day21_samples():
    from aoc2016.day21.d21 import ScrambledLettersAndHash

    test = ScrambledLettersAndHash("./python/aoc2016/day21/sample1.txt")
    assert test.scramble("abcde") == "decab"


def test_day21(private_aoc):
    from aoc2016.day21.d21 import ScrambledLettersAndHash

    puzzle = ScrambledLettersAndHash(private_aoc.input_file)
    assert puzzle.scramble("abcdefgh") == private_aoc.answer(1)
    assert puzzle.find_unscrambled("fbgdceah") == private_aoc.answer(2)


def test_day22_samples():
    from aoc2016.day22.d22 import GridComputing

    test = GridComputing("./python/aoc2016/day22/sample1.txt")
    assert test.steps_to_move_goal() == 7


def test_day22(private_aoc):
    from aoc2016.day22.d22 import GridComputing

    puzzle = GridComputing(private_aoc.input_file)
    assert puzzle.viable_pairs_count() == private_aoc.answer(1)
    assert puzzle.steps_to_move_goal() == private_aoc.answer(2)


def test_day23_samples():
    from aoc2016.day23.d23 import SafeCracking

    test = SafeCracking("./python/aoc2016/day23/sample1.txt")
    assert test.run_assembunny_code_adhoc(eggs_number=7) == 3


def test_day23(private_aoc):
    from aoc2016.day23.d23 import SafeCracking

    puzzle = SafeCracking(private_aoc.input_file)
    assert puzzle.run_assembunny_code_adhoc(eggs_number=7) == private_aoc.answer(1)
    assert puzzle.run_assembunny_code(eggs_number=7) == private_aoc.answer(1)
    assert puzzle.run_assembunny_code(eggs_number=12) == private_aoc.answer(2)


def test_day24_samples():
    from aoc2016.day24.d24 import AirDuctSpelunking

    test = AirDuctSpelunking("./python/aoc2016/day24/sample1.txt")
    assert test.min_steps_to_meet_all_numbers() == 14


def test_day24(private_aoc):
    from aoc2016.day24.d24 import AirDuctSpelunking

    puzzle = AirDuctSpelunking(private_aoc.input_file)
    assert puzzle.min_steps_to_meet_all_numbers() == private_aoc.answer(1)
    assert puzzle.min_steps_to_meet_all_numbers_and_return() == private_aoc.answer(2)


def test_day25(private_aoc):
    from aoc2016.day25.d25 import ClockSignal

    puzzle = ClockSignal(private_aoc.input_file)
    assert puzzle.find_minimum_init_value() == private_aoc.answer(1)
