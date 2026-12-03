from pathlib import Path
from textwrap import dedent

from myutils.geometry import Point, find_connected_components
from myutils.io_handler import get_input_data
from myutils.utils import process_int_list


class TheStarsAlign:
    def __init__(self, filename):
        values = process_int_list(text=Path(filename).read_text(), accepted_signs="+-")
        self.points = [Point(*v[:2]) for v in values]
        self.velocities = [Point(*v[2:]) for v in values]

    def align_stars(self):
        self.iterations = 0
        while True:
            self.iterations += 1
            for i in range(len(self.points)):
                self.points[i] += self.velocities[i]
            connected_components, _ = find_connected_components(self.points, Point.n9)
            if len(connected_components) < 10:
                break
        y_min = min(p.y for p in self.points)
        y_max = max(p.y for p in self.points)
        x_min = min(p.x for p in self.points)
        x_max = max(p.x for p in self.points)
        result = []
        for y in range(y_min, y_max + 1):
            for x in range(x_min, x_max + 1):
                result.append("#" if Point(x, y) in self.points else ".")
            result.append("\n")
        result.pop()  # remove the last newline character
        return "".join(result)


if __name__ == "__main__":
    data = get_input_data(__file__)

    test = TheStarsAlign("sample1.txt")
    a = test.align_stars()
    b = dedent("""\
        #...#..###
        #...#...#.
        #...#...#.
        #####...#.
        #...#...#.
        #...#...#.
        #...#...#.
        #...#..###""")
    assert a == b
    assert test.iterations == 3

    print("Tests passed, starting with the puzzle")

    puzzle = TheStarsAlign(data.input_file)

    print(puzzle.align_stars())
    print(puzzle.iterations)
