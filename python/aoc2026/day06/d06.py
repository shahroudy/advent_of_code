from collections import deque
from functools import reduce
from pathlib import Path

from myutils.geometry import Point
from myutils.io_handler import get_input_data
from myutils.utils import read_undirected_graph_of_ints


class ObscuredAirfield:
    def __init__(self, filename):
        self.graph = read_undirected_graph_of_ints(Path(filename).read_text(), accepted_signs="")

    def middle_light_id(self):
        current = {light for light, neighbors in self.graph.items() if len(neighbors) == 2}
        not_visited = set(self.graph.keys()) - current
        while True:
            current = not_visited & reduce(set.union, [self.graph[c] for c in current], set())
            not_visited -= current
            if len(not_visited) == 0:
                return current.pop()

    def distances_from(self, start):
        dist = {start: 0}
        q = deque([start])
        while q:
            current = q.popleft()
            for neighbor in self.graph[current]:
                if neighbor not in dist:
                    dist[neighbor] = dist[current] + 1
                    q.append(neighbor)
        return dist

    def coordinates_of_light(self, fixed_coordinates, goal_id):
        fixed_lights = {id: Point(*location) for id, location in fixed_coordinates.items()}
        distances = {i: self.distances_from(i) for i in fixed_lights.keys()}
        lights_map = fixed_lights.copy()
        current = fixed_lights.copy()
        taken_points = set(fixed_lights.values())
        while goal_id not in lights_map:
            previous, current = current, {}
            for ref_id, ref_loc in previous.items():
                for node_id in self.graph[ref_id] - lights_map.keys():
                    possible_locations = set(
                        [
                            location
                            for location in ref_loc.n4()
                            if location not in taken_points
                            and all(
                                location.manhattan_dist(known_location)
                                == distances[known_id][node_id]
                                for known_id, known_location in fixed_lights.items()
                            )
                        ]
                    )
                    if len(possible_locations) == 1:
                        current[node_id] = possible_locations.pop()
                        taken_points.add(current[node_id])
            lights_map |= current
        goal_location = lights_map[goal_id]
        return str(goal_location.x) + "," + str(goal_location.y)


if __name__ == "__main__":
    data = get_input_data(__file__)

    assert ObscuredAirfield("sample1.txt").middle_light_id() == 6
    assert (
        ObscuredAirfield("sample1.txt").coordinates_of_light(
            {
                1: (11, 20),
                2: (10, 22),
                3: (12, 20),
            },
            7,
        )
        == "12,22"
    )

    print("Tests passed, starting with the puzzle")

    puzzle = ObscuredAirfield(data.input_file)
    print(puzzle.middle_light_id())
    print(
        puzzle.coordinates_of_light(
            {
                1: (47, 30),
                2: (29, 59),
                3: (56, 35),
            },
            2026,
        )
    )
