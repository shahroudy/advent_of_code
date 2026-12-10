import cProfile
import os
import re
from collections import *
from collections import Counter, defaultdict, deque, namedtuple
from copy import deepcopy
from functools import *
from functools import cache, cmp_to_key, reduce
from itertools import *
from itertools import combinations, combinations_with_replacement, permutations, product
from math import prod
from pathlib import Path
from typing import override

import numpy as np
import scipy as sp
from myutils.exrange import (
    ExRange,
    range_includes,
    range_is_included,
    ranges_minus,
    ranges_overlap,
    ranges_sub_super_set,
)
from myutils.geometry import *
from myutils.geometry import (
    Point,
    Point3D,
    connected_region,
    find_connected_components,
    inner_border,
    outer_border,
    region_perimeter,
)
from myutils.grammar import count_matching_inputs
from myutils.io_handler import get_input_data, submit_answer
from myutils.matching import find_match_dict
from myutils.matrix import (
    concat_2d_matrices,
    find_all_points_with_value,
    flip,
    hstack,
    mirror,
    rotate,
    rotate_90,
    rotate_180,
    rotate_270,
    sub_matrix,
    tile_side,
    transpose,
    tuple_matrix,
    vstack,
)
from myutils.pixel2d import Pixel2D, range2d_intersection, range2d_overlap
from myutils.search import (
    Search,
    Search_All_Goals,
    Search_AStar,
    Search_BFS,
    Search_DFS,
    Search_DFS_MaxCost,
    Search_Dijkstra,
    Search_MinHeap,
)
from myutils.utils import (
    find_all_per_line_re,
    find_all_re,
    get_sample_number,
    multiply,
    print_with_color,
    process,
    process_int_list,
    process_int_list_dict,
    read_directed_graph_of_ints,
    read_directed_graph_of_regex,
    read_int_line_groups,
    read_ints,
    read_line_groups,
    read_map_dict_of_sets_of_3D_points,
    read_map_dict_of_sets_of_points,
    read_map_of_digits,
    read_plain_map,
    read_points_per_line,
    read_ranges,
    read_undirected_graph_of_ints,
    read_undirected_graph_of_regex,
    recursive_split,
    save_image,
)
from myutils.voxel3d import Voxel3D, range3d_intersection, range3d_overlap
from sympy import Symbol
from sympy.solvers import solve


class MySearch(Search):
    State = namedtuple("state", ["point", "cost"])

    def get_next_states(self, state):
        raise NotImplementedError

    def is_goal(self, state):
        raise NotImplementedError

    def heuristic(self, state):
        raise NotImplementedError

    def state_core(self, state):
        """
        Core presentation of the state, in an immutable form.
        Used to avoid repetition of the same state in the search.

        Args:
            state: The state to be processed.

        Returns:
            The immutable core state.
        """
        raise NotImplementedError

    # def get_result(self, state): # implement here if it's not just state.cost
    #     return state.cost

    # def cost(self, state): # implement here if it's not just state.cost
    #     return state.cost

    # def search(self, initial_state=None):
    #     raise NotImplementedError


class MapSearch(Search_Dijkstra):
    State = namedtuple("state", ["point", "steps", "cost"])

    def get_next_states(self, state):
        point, steps, cost = state
        for n in point.n4():
            if hasattr(self, "rows") and hasattr(self, "cols"):
                if not n.is_inside(self):
                    continue
            if hasattr(self, "nodes"):
                if n not in self.nodes:
                    continue
            if hasattr(self, "walls"):
                if n in self.walls:
                    continue
            cv = self.nodes[point]
            nv = self.nodes[n]
            new_cost = abs(cv - nv)
            yield self.State(n, steps + 1, cost + new_cost)

    # def state_core(self, state):
    #     return state.point

    # def cost(self, state): # implement here if it's not just state.cost
    #     raise NotImplementedError

    # def heuristic(self, state):
    #     return state.point.manhattan(self.goal)

    # def get_result(self, state):
    #     return state.cost

    # def is_goal(self, state):
    #     return state.point == self.goal


class Puzzle:
    def __init__(self, filename):
        self.input_text = Path(filename).read_text()
        # self.inp = self.input_text.splitlines()

        # self.inp = read_ints(text=self.input_text, accepted_signs="+-")
        # self.inp = read_line_groups(text=self.input_text)
        # self.inp = read_int_line_groups(text=self.input_text, accepted_signs="+-")
        # self.inp = process_int_list(text=self.input_text, accepted_signs="+-")
        # self.inp = process_int_list_dict(text=self.input_text, accepted_signs="+-")
        # self.inp = read_points_per_line(self.input_text, accepted_signs="+-")
        # self.inp, self.rows, self.cols = read_plain_map(self.input_text)
        # self.inp, self.rows, self.cols = read_map_of_digits(self.input_text)
        # self.inp, self.rows, self.cols = read_map_dict_of_sets_of_points(self.input_text)
        # self.inp, self.planes, self.rows, self.cols = read_map_dict_of_sets_of_3D_points(self.input_text)

        # self.inp = read_undirected_graph_of_ints(text=self.input_text, accepted_signs="+-")
        # self.inp = read_directed_graph_of_ints(text=self.input_text, accepted_signs="+-")
        # self.inp = read_directed_graph_of_regex(pattern=r"(\w+)", text=self.input_text)
        # self.inp = read_undirected_graph_of_regex(pattern=r"(\w+)", text=self.input_text)

        # first, second = self.input_text.split("\n\n")
        # self.ranges = read_ranges(text=first, range_sep="\n", bounds_sep="-", end_inclusive=True)

        # self.inp = process(text=self.input_text)

        # self.inp = recursive_split(self.input_text, "\n:", strip=True)
        # self.inp = find_all_re(r"(\d+)", text=self.input_text)
        # self.inp = find_all_per_line_re(r"(\d+)", text=self.input_text)

        # for easy setting of different parameters for samples vs real data
        self.sample_number = get_sample_number(filename)
        self.parameter = {
            0: 100,  # real data
            1: 10,  # sample 1
            2: 10,  # sample 2
            3: 10,  # sample 3
            4: 10,  # sample 4
            5: 10,  # sample 5
            6: 10,  # sample 6
            7: 10,  # sample 7
            8: 10,  # sample 8
            9: 10,  # sample 9
        }[self.sample_number]

    def calc1(self):
        # s = MapSearch(walls=set())
        s = MapSearch(nodes=self.inp)
        # s = MapSearch(rows=100, cols=100)
        min_dist, backtrack = s.search(initial_state=MapSearch.State(Point(0, 0), 0, 0))
        goal_dist = min_dist.get(Point(self.cols - 1, self.rows - 1), None)
        return goal_dist

    def calc2(self):
        return None

    def calc0(self):
        # s = MySearch()
        # s.search(initial_state=MySearch.State(0, 0))

        # s = MapSearch(walls=set(), nodes=set(), rows=100, cols=100)
        # min_dist, backtrack = s.search(initial_state=MapSearch.State(Point(0, 0), 0, 0))
        # goal_dist = min_dist.get(Point(goal), None)

        # x = Symbol("x")
        # y = Symbol("y")
        # s = solve(x**2 - 1, x)
        pass


def test_samples(filename, answer1, answer2):
    if answer1 is None and answer2 is None:
        return
    test = Puzzle(filename)
    assert answer1 is None or test.calc1() == answer1
    assert answer2 is None or test.calc2() == answer2


if __name__ == "__main__":
    data = get_input_data(__file__)

    # region Tests
    # assert Puzzle("sample1.txt").calc1() == 0
    # assert Puzzle("sample2.txt").calc1() == 0
    # assert Puzzle("sample3.txt").calc1() == 0
    # assert Puzzle("sample4.txt").calc1() == 0
    # assert Puzzle("sample5.txt").calc1() == 0
    # assert Puzzle("sample6.txt").calc1() == 0
    # assert Puzzle("sample7.txt").calc1() == 0
    # assert Puzzle("sample8.txt").calc1() == 0
    # assert Puzzle("sample9.txt").calc1() == 0

    # assert Puzzle("sample1.txt").calc2() == 0
    # assert Puzzle("sample2.txt").calc2() == 0
    # assert Puzzle("sample3.txt").calc2() == 0
    # assert Puzzle("sample4.txt").calc2() == 0
    # assert Puzzle("sample5.txt").calc2() == 0
    # assert Puzzle("sample6.txt").calc2() == 0
    # assert Puzzle("sample7.txt").calc2() == 0
    # assert Puzzle("sample8.txt").calc2() == 0
    # assert Puzzle("sample9.txt").calc2() == 0
    # endregion

    test_samples("sample1.txt", None, None)
    test_samples("sample2.txt", None, None)
    test_samples("sample3.txt", None, None)
    test_samples("sample4.txt", None, None)
    test_samples("sample5.txt", None, None)
    test_samples("sample6.txt", None, None)
    test_samples("sample7.txt", None, None)
    test_samples("sample8.txt", None, None)
    test_samples("sample9.txt", None, None)

    print("Tests passed, starting with the puzzle")

    puzzle = Puzzle(data.input_file)

    submit_answers = True
    # cProfile.run("print(answer1 := puzzle.calc1())")
    print(answer1 := puzzle.calc1())
    if submit_answers and answer1 is not None:
        submit_answer(answer1, "a", data)
    # cProfile.run("print(answer2 := puzzle.calc2())")
    print(answer2 := puzzle.calc2())
    if submit_answers and answer2 is not None:
        submit_answer(answer2, "b", data)
    exit()

    print(puzzle.calc1())
    print(puzzle.calc2())

    from datetime import datetime

    print("Current system time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
