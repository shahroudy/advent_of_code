from pathlib import Path

from myutils.io_handler import get_input_data
from myutils.utils import find_all_re


class TheSumOfItsParts:
    def __init__(self, filename):
        self.orders = find_all_re(
            r"Step (\w) must be finished before step (\w) can begin.",
            text=Path(filename).read_text(),
        )
        self.steps = set(i[0] for i in self.orders) | set(i[1] for i in self.orders)

    def simple_order(self):
        remaining_steps = self.steps.copy()
        result = []
        while remaining_steps:
            not_possible_steps = set(a for b, a in self.orders if b in remaining_steps)
            possible_steps = remaining_steps - not_possible_steps
            current_step = min(possible_steps)
            remaining_steps.discard(current_step)
            result.append(current_step)
        return "".join(result)

    def time_needed(self, token, extra_time_needed):
        return extra_time_needed + ord(token) - ord("A") + 1

    def multi_worker_completion_time(self, workers_count=5, extra_time_needed=60):
        remaining_steps = self.steps.copy()
        timer = 0
        done_time = {}
        workers = set()
        while remaining_steps:
            workers = {w for w in workers if done_time[w] > timer}
            not_possible_steps = set(a for b, a in self.orders if b in remaining_steps | workers)
            possible_steps = list(remaining_steps - not_possible_steps - workers)
            free_workers = workers_count - len(workers)
            current_steps = set(sorted(possible_steps)[:free_workers])
            done_time.update(
                {step: timer + self.time_needed(step, extra_time_needed) for step in current_steps}
            )
            remaining_steps = remaining_steps - current_steps
            workers.update(current_steps)
            timer = min(done_time[w] for w in workers)
        return timer


if __name__ == "__main__":
    data = get_input_data(__file__)

    assert TheSumOfItsParts("sample1.txt").simple_order() == "CABDFE"
    assert TheSumOfItsParts("sample1.txt").multi_worker_completion_time(2, 0) == 15

    print("Tests passed, starting with the puzzle")

    puzzle = TheSumOfItsParts(data.input_file)

    print(puzzle.simple_order())
    print(puzzle.multi_worker_completion_time())
