from itertools import combinations
from pathlib import Path

from myutils.geometry import Point
from myutils.io_handler import get_input_data
from myutils.utils import read_map_dict_of_sets_of_points


class FoggyForest:
    def __init__(self, filename):
        sets, _, _ = read_map_dict_of_sets_of_points(Path(filename).read_text())
        self.points = sets["#"]

    def number_of_grid_aligned_squares(self):
        squares = set()
        for a, b in combinations(self.points, 2):
            c, d = Point(a.x, b.y), Point(b.x, a.y)
            min_x, max_x = min(a.x, b.x), max(a.x, b.x)
            min_y, max_y = min(a.y, b.y), max(a.y, b.y)
            if c in self.points and d in self.points and (max_x - min_x) == (max_y - min_y):
                squares.add(tuple(sorted([a.tuple, b.tuple, c.tuple, d.tuple])))
        return len(squares)

    def number_of_rotated_squares(self):
        squares = set()
        for a, b in combinations(self.points, 2):
            c = a.rotate_around(b, 90)
            d = b.rotate_around(a, -90)
            if c in self.points and d in self.points:
                squares.add(tuple(sorted([a.tuple, b.tuple, c.tuple, d.tuple])))
        return len(squares)


if __name__ == "__main__":
    data = get_input_data(__file__)

    assert FoggyForest("sample1.txt").number_of_grid_aligned_squares() == 2
    assert FoggyForest("sample2.txt").number_of_grid_aligned_squares() == 5
    assert FoggyForest("sample3.txt").number_of_grid_aligned_squares() == 30

    assert FoggyForest("sample4.txt").number_of_rotated_squares() == 6
    assert FoggyForest("sample5.txt").number_of_rotated_squares() == 6
    assert FoggyForest("sample6.txt").number_of_rotated_squares() == 5
    assert FoggyForest("sample7.txt").number_of_rotated_squares() == 196

    print("Tests passed, starting with the puzzle")

    puzzle = FoggyForest(data.input_file)

    print(puzzle.number_of_grid_aligned_squares())
    print(puzzle.number_of_rotated_squares())
