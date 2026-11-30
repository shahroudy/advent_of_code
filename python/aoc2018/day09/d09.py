from collections import deque
from pathlib import Path

from myutils.io_handler import get_input_data
from myutils.utils import read_ints


class MarbleMania:
    def __init__(self, filename):
        self.players, self.last_marble_points = read_ints(Path(filename).read_text())

    def winning_score(self, last_marble_factor=1):
        circle = deque([0])
        scores = [0] * self.players
        for marble in range(1, self.last_marble_points * last_marble_factor + 1):
            if marble % 23:
                circle.rotate(-1)
                circle.append(marble)
            else:
                circle.rotate(7)
                scores[marble % self.players] += marble + circle.pop()
                circle.rotate(-1)
        return max(scores)


if __name__ == "__main__":
    data = get_input_data(__file__)

    assert MarbleMania("sample1.txt").winning_score() == 32
    assert MarbleMania("sample2.txt").winning_score() == 8317
    assert MarbleMania("sample3.txt").winning_score() == 146373
    assert MarbleMania("sample4.txt").winning_score() == 2764
    assert MarbleMania("sample5.txt").winning_score() == 54718
    assert MarbleMania("sample6.txt").winning_score() == 37305

    print("Tests passed, starting with the puzzle")

    puzzle = MarbleMania(data.input_file)

    print(puzzle.winning_score())
    print(puzzle.winning_score(last_marble_factor=100))
