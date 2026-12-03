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

## Day 3: [Foggy Forest](https://adventofcode.com/2026/day/3) &rarr; [Solution](./day03/d03.py)
We have a grid of 2D and we need to find:
* The number of grid-aligned squares (part 1)
* The number of rotated squares (part 2)

For part 1:
* We check all pairs of points.
* We calculate the coordinates of the other two corners of the square
* We check if these calculated corners exist in the set of points to confirm the square.
* We ensure that the sides of the square are equal to confirm it is a valid square.
* We add the square to the set of found squares to avoid counting duplicates.

For part 2, we check all pairs of points and see if they can form the opposite corners of a rotated square.
* We calculate the coordinates of the other two corners by rotating the points around each other by 90 and -90 degrees.
* We check if these calculated corners exist in the set of points to confirm the square.
* We add the square to the set of found squares to avoid counting duplicates.

### Optimization
At first, one may try to check all possible combinations of four points to see if they form a square.\
However, this approach is inefficient as it has a time complexity of O(n^4) for n points.\
By using the pairwise approach described above, we reduce the complexity to O(n^2) while still correctly identifying all squares.\
The input size was in the order of a thousand points, making the O(n^2) approach feasible and O(n^4) approach impractical.
