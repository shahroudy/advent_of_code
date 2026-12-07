---
name: create-aoc-day
description: Create an Advent of Code day folder from the repository's Python template, using today's date or a supplied year and day.
argument-hint: "[year day]"
---

# Create an Advent of Code day

Use the repository-root `.venv` for every Python command: `.venv\Scripts\python.exe` on
Windows or `.venv/bin/python` on POSIX. Run pip only as `<repo-venv-python> -m pip`; never use
global `python`, `python3`, or `pip`. If the repository `.venv` is missing or unusable, report the
blocker rather than falling back to a global interpreter.

## 1. Resolve the target

- Work directly in the current repository checkout and the resolved private data root. Do not
  create, switch to, or request a new worktree or isolated checkout for this workflow.
- If the current checkout or resolved private data root cannot be written to, report the blocker
  rather than silently using a different checkout.
- Use the year and day supplied by the user, if any. Default an omitted year to the current
  local year.
- If the day is omitted, use today's local day of the month only during December 1-25;
  otherwise ask the user which day to create.
- Validate the year and day; the day must be between 1 and 25. Format the day as two digits.
- Use `python/aocYYYY/dayDD` as the destination. If the year folder is missing, ask the user
  before creating it. If the day folder already exists, stop and ask the user how to proceed;
  never overwrite or merge into it without explicit permission.
- Resolve the private data root with `myutils.aoc_data.require_aoc_input_root`. If the private
  input file already exists, ask how to proceed; never overwrite or truncate it.

## 2. Copy the template

- Copy the entire `python/myutils/day00` folder into the destination.
- Rename `d00.py` to `dDD.py` and `d00d.py` to `dDDd.py` in the copy.
- Preserve the contents of both scripts and all other template files, including empty samples.
  Do not modify the template, generate puzzle answers, or fetch private inputs.

## 3. Create the private input placeholder

- Create an empty `YYYY/aocYYYY_dayDD.txt` under the resolved private data root, creating its
  year folder if needed. Create the file exclusively so an existing input is never truncated.
- Do not create an answer JSON until the user explicitly supplies accepted answers.

## 4. Verify and report

- Verify that the destination contains all template files, with the two scripts renamed as
  specified, and that their contents match the template.
- Verify that the private input placeholder exists and is empty.
- Report the created folder, script names, and private input placeholder. If creation or
  verification fails, report the error rather than claiming success.
