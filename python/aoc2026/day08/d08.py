from functools import cache
from pathlib import Path

from myutils.io_handler import get_input_data


class WordPass:
    def __init__(self, filename):
        values = [line.split()[-1] for line in Path(filename).read_text().splitlines()]
        self.seed, self.start, self.length = [int(v) if v.isdigit() else v for v in values]

    @cache
    def full_password_length_at_step(self, step):
        return (step * (step + 1) // 2) + len(self.seed)

    @cache
    def find_step_number_for_password_index(self, i):
        lower_bound = 0
        upper_bound = i  # the string is always longer than the step number!
        needed_length = i + 1
        while lower_bound < upper_bound - 1:
            m = (lower_bound + upper_bound) // 2
            string_length_at_step_m = self.full_password_length_at_step(m)
            if string_length_at_step_m == needed_length:
                return m
            elif string_length_at_step_m > needed_length:
                upper_bound = m
            else:
                lower_bound = m
        return upper_bound

    def find_char_at_index(self, i):
        if i < len(self.seed):
            return self.seed[i]
        step = self.find_step_number_for_password_index(i)
        index_in_steps_generated_substring = i - self.full_password_length_at_step(step - 1)
        return self.find_char_at_index(2 * (step - 1) - index_in_steps_generated_substring)

    def password(self, start_offset=0):
        return "".join(
            self.find_char_at_index(index + start_offset + self.start - 1)
            for index in range(self.length)
        )


if __name__ == "__main__":
    data = get_input_data(__file__)

    sample = WordPass("sample1.txt")
    assert sample.password(0) == "dceacbed"
    assert sample.password(100_000_000_000_000) == "edebcaac"

    print("Tests passed, starting with the puzzle")

    puzzle = WordPass(data.input_file)
    print(puzzle.password(0))
    print(puzzle.password(100_000_000_000_000))
