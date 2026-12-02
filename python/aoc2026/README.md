# Advent of Code 2026

## Day 1: [Dusty Shed](https://adventofcode.com/2026/day/1) &rarr; [Solution](./day01/d01.py)
We have a list of ID numbers and we need to find:
* The product of the three most common IDs (part 1)
* The product of the three least common IDs (part 2)

Here the 'collection.Counter' was very handy to find the frequency of each ID, and then its `most_common` method helped to sort the `(id, count)` tuples by their count.

## Day 2: [Fulminating Farmland](https://adventofcode.com/2026/day/2) &rarr; [Solution](./day02/d02.py)
We have a robot that travels through a farmland with colored tiles.\
The tiles are colored in a repeating pattern of "roygbv", and the robot starts on a red (r) tile.\
It should pick the next color from the input program.\
* In part 1, we need to calculate the total travel distance of the robot following the input program.
* In part 2, we need to calculate the maximum possible travel distance by choosing the optimal order of colors.

To make the implementation easier, one can define a distance function that calculates the travel distance between two colors based on their positions in the "roygbv" pattern.\
Then the solution to part 1 will be trivial.\
For part 2, an efficient solution is to keep track of the remaining colors in a dictionary and always choose the color that maximizes the travel distance from the current position.
