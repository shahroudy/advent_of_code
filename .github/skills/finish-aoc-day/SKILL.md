---
name: finish-aoc-day
description: Finish and review one solved Advent of Code day in this repository. Use after a solution is working to name the puzzle and part methods, clean imports, document the solution, add sample and private-input pytest coverage, store user-confirmed answers in the sibling private repository, run focused validation, and report algorithm improvements in chat.
argument-hint: "[year day] [accepted answers as a JSON array]"
---

# Finish an Advent of Code day

Complete the full post-solution workflow without rewriting the algorithm unless the user asks.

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
- This naming step intentionally changes the solution API; do not make unrelated API changes.

## 4. Clean imports

- Use the Pylance `source.unusedImports` refactoring on the target Python file when available.
- Remove wildcard or duplicate imports only when symbol usage proves they are unnecessary.
- Preserve imports used by helper methods, the sample assertions, or the `__main__` block.
- Do not change the solution API or algorithm as part of import cleanup.

## 5. Clean the day folder

- Inspect the day's folder for unnecessary files, such as empty text files and unused scripts.
- Remove files only when their purpose and lack of use are clear; preserve the solution, samples,
  and any files used by tests or other code.
- If unsure whether a file is needed, ask the user before deleting it.

## 6. Document the solution

- Add or update the day's section in `python/aocYYYY/README.md`, following the formatting and
  placement of the other days in that year's README. Link the official puzzle title to
  `https://adventofcode.com/YYYY/day/D` and the solution to `./dayDD/dDD.py`.
- In English, briefly explain what each part computes and how the existing solution works.
  Describe the actual implementation in your own words, rather than copying the puzzle text.
- Preserve other days' content; do not duplicate an existing day section or include private
  inputs or answers.

## 7. Add tests

- Update the matching `python/test/test_aocYYYY.py`; do not create a second test module for the day.
- Add or update exactly:
  - `test_dayDD_samples`, using sample assertions already present in the solution's `__main__`
    block or values explicitly supplied by the user.
  - `test_dayDD(private_aoc)`, constructing the same class with `private_aoc.input_file` and
    comparing part methods with `private_aoc.answer(1)` and `private_aoc.answer(2)`.
- Use the renamed class and part methods, preserving constructor arguments and sample-specific
  parameters from the solution.
- Do not invent sample expectations. If expected values cannot be recovered from the code or user,
  ask for them.

## 8. Store accepted private answers

- Resolve private data with `myutils.aoc_data.require_aoc_input_root`. An explicit `aoc_inputs`
  environment variable takes precedence; otherwise the helper finds a sibling
  `advent_of_code_inputs_and_answers` folder.
- When the user supplied accepted answers, run:

  ```text
  <workspace-python> .github/skills/finish-aoc-day/scripts/store_answers.py YEAR DAY '[JSON ARRAY]'
  ```

- The helper validates the answer shape and writes
  `YYYY/aocYYYY_dayDD.json` in the private root. Never create an answer file in this public repo.
- If no accepted answers were supplied, finish the public-repository work and run sample validation.
  Report calculated private candidates without storing or asserting them, then ask the user to
  confirm accepted values.
- Never echo private input contents or the private answer file contents in the response.

## 9. Validate

- Run Pylance diagnostics for all changed Python files.
- Run the smallest relevant pytest selection from the public repository root:

  ```text
  pytest -q python/test/test_aocYYYY.py -k dayDD
  ```

- Run the separate data-helper tests when changing private-data discovery:

  ```text
  pytest -q python/test/test_aoc_data.py
  ```

- Report skipped private tests or missing answers explicitly. Do not weaken assertions to turn a
  missing private answer into a pass.

## 10. Review in chat

End with a concise review of the finalized solution:

1. Explain the core approach and why it is correct.
2. State time and space complexity.
3. Identify concrete edge cases or correctness concerns.
4. Give at most three prioritized algorithm/code improvements, with estimated impact.
5. Distinguish suggested improvements from changes actually made.

Do not apply suggested performance or design refactors unless the user requests them separately.
