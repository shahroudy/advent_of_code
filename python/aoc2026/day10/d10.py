from collections import namedtuple
from pathlib import Path

from myutils.geometry import Point
from myutils.io_handler import get_input_data
from myutils.search import Search_AStar, Search_Dijkstra
from myutils.utils import multiply, read_map_dict_of_sets_of_points


class PathToShelterSearch(Search_Dijkstra):
    State = namedtuple("state", ["point", "cost"])

    def get_next_states(self, state):
        for n in state.point.n4():
            if n in self.nodes:
                yield self.State(n, state.cost + 1)


class BroadcastModeSearch(Search_AStar):
    State = namedtuple("state", ["robots", "cost"])

    def get_next_states(self, state):
        for step in [Point(-1, 0), Point(1, 0), Point(0, -1), Point(0, 1)]:
            dest = {r: r + step for r in state.robots}
            robots_to_move = set(state.robots)
            blocked = {robot for robot in state.robots if dest[robot] not in self.nodes}
            robots_to_move -= blocked

            while blocked:
                blocked = {r for r in robots_to_move if dest[r] in blocked}
                robots_to_move -= blocked

            if robots_to_move:
                yield self.State(
                    tuple(dest[r] if r in robots_to_move else r for r in state.robots),
                    state.cost + 1,
                )

    def is_goal(self, state):
        return all(r in self.goals for r in state.robots)

    def heuristic(self, state):
        return max(self.dists[r] for r in state.robots)

    def state_core(self, state):
        return tuple(sorted([(r.x, r.y) for r in state.robots]))


class IcyExpanse:
    def __init__(self, filename):
        self.regions = [
            read_map_dict_of_sets_of_points(region)[0]
            for region in Path(filename).read_text().split("\n\n")
        ]
        self.find_distances_to_shelters()

    def find_distances_to_shelters(self):
        for region in self.regions:
            path = region["S"] | region["@"] | region["."]
            region_distances_to_shelters = {p: float("Inf") for p in path}
            for shelter in region["S"]:
                search = PathToShelterSearch(nodes=path)
                init_state = PathToShelterSearch.State(shelter, 0)
                distances, _ = search.search(initial_state=init_state)
                for point, distance in distances.items():
                    region_distances_to_shelters[point] = min(
                        region_distances_to_shelters[point], distance
                    )
            region["D"] = region_distances_to_shelters

    def product_of_minimum_individual_moves(self):
        return multiply([sum(r["D"][point] for point in r["@"]) for r in self.regions])

    def product_of_minimum_broadcast_instructions(self):
        return multiply(
            [
                BroadcastModeSearch(
                    nodes=region["."] | region["@"] | region["S"],
                    goals=region["S"],
                    dists=region["D"],
                ).search(initial_state=BroadcastModeSearch.State(region["@"], 0))
                for region in self.regions
            ]
        )


if __name__ == "__main__":
    data = get_input_data(__file__)

    assert IcyExpanse("sample1.txt").product_of_minimum_individual_moves() == 28
    assert IcyExpanse("sample2.txt").product_of_minimum_individual_moves() == 36
    assert IcyExpanse("sample3.txt").product_of_minimum_individual_moves() == 48
    assert IcyExpanse("sample4.txt").product_of_minimum_individual_moves() == 48384

    assert IcyExpanse("sample1.txt").product_of_minimum_broadcast_instructions() == 21
    assert IcyExpanse("sample2.txt").product_of_minimum_broadcast_instructions() == 16
    assert IcyExpanse("sample3.txt").product_of_minimum_broadcast_instructions() == 34
    assert IcyExpanse("sample4.txt").product_of_minimum_broadcast_instructions() == 21 * 16 * 34

    print("Tests passed, starting with the puzzle")

    puzzle = IcyExpanse(data.input_file)

    print(puzzle.product_of_minimum_individual_moves())
    print(puzzle.product_of_minimum_broadcast_instructions())
