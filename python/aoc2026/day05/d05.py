from functools import reduce
from itertools import product
from pathlib import Path

from myutils.io_handler import get_input_data
from myutils.utils import find_all_re


class RhythmicFactory:
    def __init__(self, filename):
        self.buttons = find_all_re(r"[^\[\]\s]+", Path(filename).read_text())

    def press(self, display: int, button: str):
        if button.isdigit():
            return display * 10 + int(button)
        if button.startswith("*"):
            return display * int(button[1:])
        if button.startswith("/"):
            return display // int(button[1:])
        if button[1:3] == "->":
            source, replacement = button[0], button[3]
            return int(str(display).replace(source, replacement))
        if button == "oct":
            return int(oct(display)[2:])
        if button == "bksp":
            return display // 10
        raise ValueError(f"Unknown button: {button}")

    def press_limited(self, display, button):
        new_display = self.press(display, button)
        return new_display if new_display <= 9999 else display

    def sum_distinct_reachable_in_three_presses(self):
        values = set()
        for presses in range(4):
            for sequence in product(self.buttons, repeat=presses):
                values.add(reduce(self.press, sequence, 0))
        return sum(values)

    def sum_reachable_numbers_with_four_digit_limit(self):
        values = set()
        current_values = {0}
        while current_values:
            new_values = set()
            for button, value in product(self.buttons, current_values):
                if (display := self.press_limited(value, button)) not in values:
                    new_values.add(display)
            values |= (current_values := new_values)
        return sum(values)


if __name__ == "__main__":
    data = get_input_data(__file__)

    assert RhythmicFactory("sample1.txt").sum_distinct_reachable_in_three_presses() == 4268
    assert RhythmicFactory("sample1.txt").sum_reachable_numbers_with_four_digit_limit() == 35332647

    print("Tests passed, starting with the puzzle")

    puzzle = RhythmicFactory(data.input_file)
    print(puzzle.sum_distinct_reachable_in_three_presses())
    print(puzzle.sum_reachable_numbers_with_four_digit_limit())
