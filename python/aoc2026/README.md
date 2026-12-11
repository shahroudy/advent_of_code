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

## Day 4: [Perilous Pier](https://adventofcode.com/2026/day/4) &rarr; [Solution](./day04/d04.py)
We are given a list of barcodes, each containing a sequence of known colors and unknown ones represented by `?`.\
A printer repeats a sequence of color instructions until it reaches the required barcode length.\
And we need to determine the minimum length of the instruction sequence that can generate each barcode.

* In part 1, we find the shortest instruction sequence for each barcode and sum their lengths.
* In part 2, we join the input lines into one barcode and find its shortest instruction sequence.

For each barcode, my solution tries instruction lengths in increasing order. It splits the barcode
into chunks of that length and compares every pair of chunks, rejecting a length if corresponding
known colors disagree. Unknown positions can match any color, and a final partial chunk only needs
to match the positions it contains. The first valid length is therefore the minimum.

### Optimization
The naive approach would be to try all possible instruction lengths and check if they can generate the barcode.\
However, this can be inefficient for long barcodes like for part 2.\
By starting from length 1 and increasing, and by rejecting lengths as soon as a conflict is found, we minimize the number of checks needed.\
This ensures that we find the minimum valid instruction length efficiently.

## Day 5: [Rhythmic Factory](https://adventofcode.com/2026/day/5) &rarr; [Solution](./day05/d05.py)
We operate a fancy microwave display that shows digits and has some special buttons for manipulating the displayed number.\

* In part 1, we need to find all the possible numbers reachable with at most three button presses.
* In part 2, we need to find all the possible numbers reachable with the four-digit limit on the display. If the operation leads to a number exceeding four digits, it is ignored.

Implementing  the solution is rather straightforward once we model the effect of each button press on the display.\
For part 1, we can simply enumerate all sequences of up to three button presses and track the resulting numbers. \
For part 2, we need to keep track of all reachable numbers, and expand them by applying each button while respecting the four-digit limit.

### Optimization
* The button operation can be implemented as string or int manipulation. The int approach is two times faster in practice because it avoids repeated string conversions and slicing.
* For part 2, keeping track of newly added states separately from the existing ones prevents redundant calculations and ensures that each button is applied only to the numbers that were just reached. This speeded up the runtime ten times for me.
* `@cache`ing the button press calls didn't provide a significant speedup in my tests, likely because the overhead of managing the cache outweighed the benefits for the typical number of calls.

## Day 6: [Obscured Airfield](https://adventofcode.com/2026/day/6) &rarr; [Solution](./day06/d06.py)
The airfield lights form a square grid, represented in the input as an undirected graph.
* In part 1, we find the ID of the light in the center of the grid.
* In part 2, we determine the coordinates of a specified light, given the coordinates of three other lights.

After a quick analysis of the input graph, it becomes clear that the input describes a complete square grid, similar to the provided example.

For part 1, my solution starts at lights with only two connections (the grid corners),
and iteratively explores new lights connected to them, till we reach the very last iteration
which eventually identifies the light farthest from any corner.

For part 2, I first computed the distances of all the lights from the 3 known lights with given coordinates.\
The idea is: for every other light, I know the Manhattan distances to the 3 known lights (from the distances computed earlier), and a candidate location must satisfy these distance constraints.\
But at first, for most of the lights, there are more than one candidate locations that satisfy the distance constraints.\
This way, I traversed the graph, around all the newly discovered lights (starting with the known 3),
and for every neighbor of these lights, I checked if there was a unique grid coordinate that satisfied the Manhattan distance constraints with all three known lights.\
If such a coordinate existed, I assigned it to the neighbor, and continued the process iteratively until the requested light was found.

## Day 7: [Lava Flows](https://adventofcode.com/2026/day/7) &rarr; [Solution](./day07/d07.py)
The instructions describe locations using fixed coordinates, offsets from other locations, and midpoints between pairs.
* In part 1, we find the coordinates of the `SHOVEL` location.
* In part 2, we find the coordinates of location `X`.

The solution creates a system of equations independently for the x- and y-coordinates. Fixed locations become constants, offsets become addition equations, and midpoint instructions become linear equations. SymPy solves each system, and the requested locations are assembled from the resulting coordinate values.

### Bugs & Issues
Not all the variables are "determined" immediately using their direct description.\
Some require propagation through the system of equations to be resolved.\
Some are appearing multiple times in the left side of the equations.\
Some do not show up in the left side, but multiple times on the right side of the equations.

### Optimization
* TODO: The equations can form a graph of dependencies and some nodes in the graph are duplicates or can be derived from others. By analyzing this graph, we might reduce the number of equations to solve, potentially improving performance.

## Day 8: [Word Pass](https://adventofcode.com/2026/day/8) &rarr; [Solution](./day08/d08.py)
A short string is iteratively extended by appending the substring of indices `[step-1 : 2*step-1)]` in reversed order, to the end of the string.\
* In part 1, we extract the password at the configured starting position.
* In part 2, we extract the same-length password after shifting that starting position by 100 trillion letters.

The ad-hoc implementation of building the string works for part 1, but it was no surprise that it should not be feasible for part 2 due to the enormous size of the expanded string.\

### Optimization
My solution avoids constructing the enormous expanded string.\
Instead, for every requested password character, the solution determines which expansion step generated it and traces it back to the seed string without ever constructing the full expanded string.\
Apparently, the the expansion at each step `n` is of size `n`, so the full expanded string, after step `n`, is of length: `len(seed) + n * (n + 1) // 2`.\
This way, we can use a binary search to efficiently determine which expansion step generated a requested index, without constructing the full expanded string.\
Then we can simply find the index of the requested character within the substring generated at that expansion step and recursively trace it back to the seed string.

## Day 10: [Icy Expanse](https://adventofcode.com/2026/day/10) &rarr; [Solution](./day10/d10.py)
The map is split into separate regions; each region is a map of characters showing walls, robots, shelters, and walkable paths.\
* In part 1, we need to find minimum moves needed by robots to reach shelters.
* In part 2, each move command gets broadcast to all robots simultaneously, and we need to find the minimum number of commands to get all the robots onto distinct shelters, at the same time.

At first glance, both parts need an A* search approach to navigate the map efficiently.\
But all the sample and real inputs are in a form that a shortest path to any shelter will give us the answer!\
This way, one needs to BFS/Dijkstra from all the shelters to find the shortest path to any shelter from all the walkable points in the map.\
Having such distances, one needs to sum up the minimum distance values for all robots to reach a shelter in part 1.

But part 2, as expected, needs a A* search over possible command sequences to coordinate all robots simultaneously onto distinct shelters.\
The calculated shortest paths (from all shelters to all walkable points) that we calculated in part 1 can serve as a very effective heuristic for the A* search in part 2, guiding the search towards efficient coordination of robots onto distinct shelters.

## Day 11: [Sprawling Warehouse](https://adventofcode.com/2026/day/11) &rarr; [Solution](./day11/d11.py)
We have an input program consisting of a set of instructions, each is either:
* Addition a constant to the accumulator
* Subtraction of the accumulator from a constant
And each of such instruction may also have a condition, either:
* If the accumulator is greater than a reference value
* If the accumulator is less than a reference value

In part 1, we start with `acc = 2026` and apply the instructions sequentially, respecting their conditions.\
Which is rather straightforward.

But in part 2, we have the output of the program (`acc = 2026`) and need to determine the possible input values that could have produced this output.

Considering the nature of the instructions, each output value may correspond to a range of possible input values.\
This way, the output of the previous instruction can be a range, therefore its input can be multiple ranges!\

**This implies that my `ExRange` class is necessary to handle multiple ranges of possible input values and handle themefficiently.**

**One important point to notice is that the conditional instructions can make the same output from two different ranges of input values, considering the cases when the condition is met or not.**

### Optimization
My implementation of the `ExRange` class sorts and merges all overlapping or contiguous ranges, after each step of `add`ing a new range, ensuring that the representation remains compact and efficient.\
This makes it inefficient if one needs to add a large number of ranges sequentially, as each addition triggers a sort and merge operation.\
**To make it efficient, I needed to keep all the ranges in a list instead (of adding them one by one), and merge them once after having all of them collected, by instantiate the `ExRange` object from the list of ranges.**
