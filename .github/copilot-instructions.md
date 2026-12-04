# Advent of Code repository instructions

- Keep private inputs and accepted answers outside this public repository. Store them under the
  resolved private data root (`aoc_inputs` or the sibling
  `advent_of_code_inputs_and_answers`) in `YYYY/aocYYYY_dayDD.txt` and
  `YYYY/aocYYYY_dayDD.json`.
- To complete a solved day, use the repository skill `finish-aoc-day`. It cleans imports, adds
  focused sample/private tests, stores confirmed answers in the private repository, validates the
  result, and reviews the algorithm.
- Follow the existing test layout in `python/test/test_aocYYYY.py`. Use test names
  `test_dayDD_samples` and `test_dayDD(private_aoc)` so the fixture can resolve the matching files.
- Preserve an existing solution's public API and working algorithm unless the user asks for a
  refactor. Put optional algorithm and code-quality suggestions in the chat.
- Never treat output calculated by the solution as an accepted answer. Write private answer JSON
  only from values the user explicitly identifies as accepted.
