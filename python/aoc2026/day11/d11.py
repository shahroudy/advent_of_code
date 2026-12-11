from pathlib import Path

from myutils.exrange import ExRange
from myutils.io_handler import get_input_data
from myutils.utils import read_ints


class SprawlingWarehouse:
    def __init__(self, filename):
        self.instructions = []
        for line in Path(filename).read_text().splitlines():
            operands = read_ints(text=line, accepted_signs="+-")
            operand, reference = operands[0], operands[1] if len(operands) > 1 else None
            addition = "acc = acc + " in line
            greater_than = ">" in line
            less_than = "<" in line
            self.instructions.append((operand, addition, greater_than, less_than, reference))

    def perform_instruction(self, line, acc):
        operand, addition, greater_than, less_than, reference = line
        if greater_than and (acc <= reference) or (less_than and (acc >= reference)):
            return acc
        return acc + operand if addition else operand - acc

    def location_id_for_item_2026(self):
        acc = 2026
        for instruction in self.instructions:
            acc = self.perform_instruction(instruction, acc)
        return acc

    def perform_reverse_instruction(self, instruction, output: ExRange):
        operand, addition, greater_than, less_than, reference = instruction
        in_ranges = []
        for out_rng in output:
            in_rng = (
                range(out_rng.start - operand, out_rng.stop - operand)
                if addition
                else range(operand - out_rng.stop + 1, operand - out_rng.start + 1)
            )
            if greater_than:
                in_ranges.append(range(max(in_rng.start, reference + 1), in_rng.stop))
                in_ranges.append(range(out_rng.start, min(out_rng.stop, reference + 1)))
            elif less_than:
                in_ranges.append(range(in_rng.start, min(in_rng.stop, reference)))
                in_ranges.append(range(max(out_rng.start, reference), out_rng.stop))
            else:
                in_ranges.append(in_rng)
        return ExRange(in_ranges)

    def count_items_at_location_2026(self):
        out_ext_rng = ExRange(range(2026, 2027))
        for instruction in reversed(self.instructions):
            out_ext_rng = self.perform_reverse_instruction(instruction, out_ext_rng)
        return out_ext_rng.length()


if __name__ == "__main__":
    data = get_input_data(__file__)

    assert SprawlingWarehouse("sample1.txt").location_id_for_item_2026() == 3545
    assert SprawlingWarehouse("sample1.txt").count_items_at_location_2026() == 40

    print("Tests passed, starting with the puzzle")

    puzzle = SprawlingWarehouse(data.input_file)

    print(puzzle.location_id_for_item_2026())
    print(puzzle.count_items_at_location_2026())
