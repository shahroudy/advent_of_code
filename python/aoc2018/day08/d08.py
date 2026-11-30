from pathlib import Path

from myutils.io_handler import get_input_data
from myutils.utils import read_ints


class MemoryManeuver:
    def __init__(self, filename):
        self.input = list(reversed(read_ints(text=Path(filename).read_text(), accepted_signs="")))
        self.metadata_sum, self.root_value = self.read_node()

    def read_node(self):
        child_count, metadata_count = self.input.pop(), self.input.pop()
        children = [self.read_node() for _ in range(child_count)]
        metadata = [self.input.pop() for _ in range(metadata_count)]
        sum_metadata = sum(metadata) + sum(child[0] for child in children)
        value = (
            sum(metadata)
            if child_count == 0
            else sum(children[m - 1][1] for m in metadata if 0 < m <= len(children))
        )
        return (sum_metadata, value)


if __name__ == "__main__":
    data = get_input_data(__file__)

    assert MemoryManeuver("sample1.txt").metadata_sum == 138
    assert MemoryManeuver("sample1.txt").root_value == 66

    print("Tests passed, starting with the puzzle")

    puzzle = MemoryManeuver(data.input_file)

    print(puzzle.metadata_sum)
    print(puzzle.root_value)
