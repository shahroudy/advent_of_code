# Advent of Code 2026

## Day 1: [Dusty Shed](https://adventofcode.com/2026/day/1) &rarr; [Solution](./day01/d01.py)
We have a list of ID numbers and we need to find:
* The product of the three most common IDs (part 1)
* The product of the three least common IDs (part 2)

Here the 'collection.Counter' was very handy to find the frequency of each ID, and then its `most_common` method helped to sort the `(id, count)` tuples by their count.
