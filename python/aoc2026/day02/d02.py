from collections import Counter
from functools import cache
from pathlib import Path

from myutils.io_handler import get_input_data


class FulminatingFarmland:
    def __init__(self, filename):
        self.program = list(Path(filename).read_text().strip())

    @cache
    def distance(self, src, dst):
        pattern = "roygbv"
        if src == dst:
            return len(pattern)
        positions = {char: i for i, char in enumerate(pattern)}
        return (positions[dst] - positions[src]) % len(pattern)

    def robot_travel(self):
        return sum(self.distance(a, b) for a, b in zip(["r"] + self.program, self.program))

    def max_robot_travel(self):
        count = dict(Counter(self.program))
        total_travel = 0
        position = "r"
        while count:
            max_dist, position = max((self.distance(position, c), c) for c in count.keys())
            total_travel += max_dist
            count[position] -= 1
            if count[position] == 0:
                del count[position]
        return total_travel


if __name__ == "__main__":
    data = get_input_data(__file__)

    assert FulminatingFarmland("sample1.txt").robot_travel() == 16
    assert FulminatingFarmland("sample2.txt").robot_travel() == 11
    assert FulminatingFarmland("sample3.txt").robot_travel() == 30
    assert FulminatingFarmland("sample4.txt").robot_travel() == 35

    assert FulminatingFarmland("sample5.txt").max_robot_travel() == 32
    assert FulminatingFarmland("sample6.txt").max_robot_travel() == 33
    assert FulminatingFarmland("sample7.txt").max_robot_travel() == 55
    assert FulminatingFarmland("sample8.txt").max_robot_travel() == 103

    print("Tests passed, starting with the puzzle")

    puzzle = FulminatingFarmland(data.input_file)

    print(puzzle.robot_travel())
    print(puzzle.max_robot_travel())
