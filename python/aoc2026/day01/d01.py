from collections import Counter
from pathlib import Path

from myutils.io_handler import get_input_data
from myutils.utils import multiply, read_ints


class DustyShed:
    def __init__(self, filename):
        self.sorted_counts = Counter(read_ints(Path(filename).read_text())).most_common()

    def most_common_IDs(self):
        return multiply([id for (id, count) in self.sorted_counts[:3]])

    def least_common_IDs(self):
        return multiply([id for (id, count) in self.sorted_counts[-3:]])


if __name__ == "__main__":
    data = get_input_data(__file__)

    assert DustyShed("sample1.txt").most_common_IDs() == 186276
    assert DustyShed("sample1.txt").least_common_IDs() == 193050

    print("Tests passed, starting with the puzzle")

    puzzle = DustyShed(data.input_file)

    print(puzzle.most_common_IDs())
    print(puzzle.least_common_IDs())
