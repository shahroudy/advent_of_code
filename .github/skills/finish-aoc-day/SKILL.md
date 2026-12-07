---
name: finish-aoc-day
description: Finish and review one solved Advent of Code day in this repository. Use after a solution is working to name the puzzle and part methods, clean imports, document the solution, add sample and private-input pytest coverage, store user-confirmed answers in the sibling private repository, run focused validation, and report algorithm improvements in chat.
argument-hint: "[year day] [accepted answers as a JSON array]"
---

# Finish an Advent of Code day

Complete the full post-solution workflow without rewriting the algorithm unless the user asks.

Use the repository-root `.venv` for every Python command: `.venv\Scripts\python.exe` on
Windows or `.venv/bin/python` on POSIX. Run pip only as `<repo-venv-python> -m pip`; never use
global `python`, `python3`, or `pip`. If the repository `.venv` is missing or unusable, report the
blocker rather than falling back to a global interpreter.

## 1. Resolve the target

- Parse the year and two-digit day from the invocation, for example `2026 04`.
- If they are omitted, infer them from the selected or open `python/aocYYYY/dayDD/dDD.py` file.
  Ask before proceeding if more than one day is plausible.
- Inspect the implementation, every sample file in that day folder, and the current
  `python/test/test_aocYYYY.py` and `python/aocYYYY/README.md`.
- Treat a user-supplied JSON array as accepted answers only when the user explicitly identifies
  them as accepted. Values calculated by this solution are candidates, not expected answers.

## 2. Identify the puzzle and part methods

- Fetch `https://adventofcode.com/YYYY/day/D` and identify the day's official puzzle title.
  If the page is unavailable or the title cannot be verified, ask the user for the title;
  do not guess.
- Read the solution and its part entry points to choose concise, descriptive method names
  that reflect what each part computes. Retain existing names when they already do so.
- Derive the main class name from the puzzle title in Python PascalCase, following existing
  year solutions; make it a valid identifier when the title contains punctuation or digits.

## 3. Rename the solution API

- Rename the main solution class to the derived puzzle name and rename generic part methods
  such as `calc1` and `calc2` to the chosen descriptive names.
- Find and update affected references, including imports, tests, sample assertions, and the
  `__main__` block. Preserve constructor arguments, sample-specific parameters, return values,
  and the working algorithm. Do not rename unrelated helpers.
- Remove unused template scaffolding, such as generic search classes, placeholder methods, or
  commented-out alternative implementations, when Pylance references or repository-wide searches
  confirm they are unused by the solution, tests, and other modules. Do not retain dead scaffolding
  merely because it was present in the template; preserve helpers used by the working solution.
- This naming step intentionally changes the solution API; do not make unrelated API changes.

## 4. Clean imports

- Use the Pylance `source.unusedImports` refactoring on the target Python file when available.
- Remove wildcard or duplicate imports only when symbol usage proves they are unnecessary.
- After removing verified-unused scaffolding, clean imports and preserve those still used by the
  solution, sample assertions, or the `__main__` block.
- Do not change the solution API or algorithm as part of import cleanup.

## 5. Simplify the `__main__` block

- In the target solution, remove the `test_samples` helper if present. Replace its calls in the
  `__main__` block with separate assertions for each known sample result, one part at a time,
  following the existing commented assertion style. Do not add assertions for unknown results.
- Remove the automatic answer-submission block from the target solution's `__main__` block;
  print each day's puzzle result instead. Retain the existing
  `print("Tests passed, starting with the puzzle")` line after the sample assertions. Remove any
  trailing code that prints the current time.

## 6. Clean the day folder

- Inspect the day's folder for unnecessary files, such as empty text files and unused scripts.
- Remove files only when their purpose and lack of use are clear; preserve the solution, samples,
  and any files used by tests or other code.
- Compare `dDDd.py` with the original `python/myutils/day00/d00d.py` template. If it is identical
  and unreferenced, remove it as an unused template script. Do not treat modified scripts or
  experimental copies as duplicates without verifying their contents and purpose.
- Treat zero-byte `sample*.txt` files as template placeholders by default. Delete them when they
  are not referenced by the solution, tests, or other code and are not intentionally used as
  empty-input test cases. Keep non-empty samples and any referenced or intentionally retained
  empty-input fixtures.
- If unsure whether a file is needed, ask the user before deleting it.

## 7. Document the solution

- Add or update the day's section in `python/aocYYYY/README.md`, following the formatting and
  placement of the other days in that year's README. Link the official puzzle title to
  `https://adventofcode.com/YYYY/day/D` and the solution to `./dayDD/dDD.py`.
- In English, briefly explain what each part computes and how the existing solution works.
  Describe the actual implementation in your own words, rather than copying the puzzle text.
- Preserve other days' content; do not duplicate an existing day section or include private
  inputs or answers.

## 8. Add tests

- Update the matching `python/test/test_aocYYYY.py`; do not create a second test module for the day.
- Add or update exactly:
  - `test_dayDD_samples`, using sample assertions already present in the solution's `__main__`
    block or values explicitly supplied by the user.
  - `test_dayDD(private_aoc)`, constructing the same class with `private_aoc.input_file` and
    comparing part methods with `private_aoc.answer(1)` and `private_aoc.answer(2)`.
- Use the renamed class and part methods, preserving constructor arguments and sample-specific
  parameters from the solution.
- Both tests are mandatory. Never omit either test, add a skip condition, or treat a skipped
  private test as passing. The full day selection must collect and pass both tests; if the private
  fixture would skip because its data root is unavailable, stop and report that blocker rather
  than claiming validation succeeded.
- Do not invent sample expectations. If expected values cannot be recovered from the code or user,
  ask for them.

## 9. Store accepted private answers

- Resolve private data with `myutils.aoc_data.require_aoc_input_root`. An explicit `aoc_inputs`
  environment variable takes precedence; otherwise the helper finds a sibling
  `advent_of_code_inputs_and_answers` folder.
- When the user supplied accepted answers, run:

  ```text
  <repo-venv-python> .github/skills/finish-aoc-day/scripts/store_answers.py YEAR DAY '[JSON ARRAY]'
  ```

- The helper validates the answer shape and writes
  `YYYY/aocYYYY_dayDD.json` in the private root. Never create an answer file in this public repo.
- After writing accepted answers, verify that the expected private JSON file exists, then run the
  full focused day test selection.
- Calculated puzzle results are only candidates; never store them as accepted answers unless the
  user explicitly confirms them. If answers are not supplied or confirmed, do not create an empty
  or guessed JSON file. Finish the public-repository work and sample validation, report candidates,
  and ask the user to confirm them. Keep the private test mandatory and clearly report that full
  day validation remains blocked until accepted answers are confirmed and stored.
- Never echo private input contents or the private answer file contents in the response.

## 10. Validate

- Run Pylance diagnostics for all changed Python files.
- Run the smallest relevant pytest selection from the public repository root:

  ```text
  <repo-venv-python> -m pytest -q python/test/test_aocYYYY.py -k dayDD
  ```

- Confirm the selection ran both `test_dayDD_samples` and `test_dayDD(private_aoc)`, both passed,
  and neither was skipped. Missing private inputs or accepted answers are blockers, not passing or
  skippable cases; do not report the day fully validated until resolved.
- Run the separate data-helper tests when changing private-data discovery:

  ```text
  <repo-venv-python> -m pytest -q python/test/test_aoc_data.py
  ```

- Report blockers explicitly. Do not weaken assertions to turn missing private data or answers into
  a pass.

## 11. Review in chat

End with a concise review of the finalized solution:

1. Explain the core approach and why it is correct.
2. State time and space complexity.
3. Identify concrete edge cases or correctness concerns.
4. Give at most three prioritized algorithm/code improvements, with estimated impact.
5. Distinguish suggested improvements from changes actually made.

Do not apply suggested performance or design refactors unless the user requests them separately.
