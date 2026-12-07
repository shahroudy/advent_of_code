import re
from pathlib import Path

from myutils.io_handler import get_input_data
from myutils.utils import find_all_re, read_ints
from sympy import Eq, Symbol
from sympy.solvers import solve


class LavaFlows:
    def __init__(self, filename):
        self.descriptions = self.process_text(text=Path(filename).read_text())
        self.solve()

    def process_text(self, text: str):
        lines = text.splitlines()
        inp = []

        for line in lines:
            vars = find_all_re(r"[A-Z]+", line)
            if vals := read_ints(line, accepted_signs="+-"):
                vars.append(tuple(vals))
            inp.append(vars)
        return inp

    def solve(self):
        self.result = []
        variables = set()
        for item in self.descriptions:
            for var in item:
                if isinstance(var, str):
                    variables.add(var)
        for dim in range(2):
            s = {var: Symbol(var) for var in variables}
            equations = []
            for line in self.descriptions:
                if len(line) == 2:
                    var, point = line
                    equations.append(Eq(s[var], point[dim]))
                elif isinstance(line[-1], tuple):
                    var1, var2, vals = line
                    equations.append(Eq(s[var1], vals[dim] + s[var2]))
                else:
                    var1, var2, var3 = line
                    equations.append(Eq(2 * s[var1], s[var2] + s[var3]))
            solutions = solve(equations)
            solutions = {
                v: int(solutions[s[v]])
                for v in variables
                if s[v] in solutions and solutions[s[v]].is_Integer
            }
            self.result.append(solutions)

    def shovel_coordinates(self):
        return str(self.result[0]["SHOVEL"]) + "," + str(self.result[1]["SHOVEL"])

    def x_coordinates(self):
        return str(self.result[0]["X"]) + "," + str(self.result[1]["X"])


if __name__ == "__main__":
    data = get_input_data(__file__)

    assert LavaFlows("sample1.txt").shovel_coordinates() == "10185,13797"

    print("Tests passed, starting with the puzzle")

    puzzle = LavaFlows(data.input_file)

    print(puzzle.shovel_coordinates())
    print(puzzle.x_coordinates())
