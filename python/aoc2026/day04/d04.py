from itertools import combinations, count
from pathlib import Path

from myutils.io_handler import get_input_data


class PerilousPier:
    def __init__(self, filename):
        self.input_text = Path(filename).read_text()
        self.inp = self.input_text.splitlines()

    def required_instructions(self, barcode):
        for length in count(1):
            parts = [barcode[i : i + length] for i in range(0, len(barcode), length)]
            for pair in combinations(parts, 2):
                if any(a != "?" and b != "?" and a != b for a, b in zip(*pair)):
                    break
            else:
                return length

    def instructions_for_all_barcode(self):
        return sum(self.required_instructions(line) for line in self.inp)

    def instructions_for_one_barcode(self):
        return self.required_instructions("".join(self.inp))


if __name__ == "__main__":
    data = get_input_data(__file__)

    assert PerilousPier("sample1.txt").instructions_for_all_barcode() == 16
    assert PerilousPier("sample2.txt").instructions_for_one_barcode() == 16

    print("Tests passed, starting with the puzzle")

    puzzle = PerilousPier(data.input_file)

    print(puzzle.instructions_for_all_barcode())
    print(puzzle.instructions_for_one_barcode())
