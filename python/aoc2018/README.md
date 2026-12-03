# Advent of Code 2018

## Day 1: [Chronal Calibration](https://adventofcode.com/2018/day/1) &rarr; [Solution](./day01/d01.py)
We are provided with a list of frequency changes and:
in part 1 we need to calculate the resulting frequency after applying all changes, which is simply the sum of all the changes.\
In part 2 we need to find the first frequency that is reached twice.\
Warm up on:
* list
* sum(list)
* set
* itertools.cycle (to repeat the list indefinitely)

## Day 2: [Inventory Management System](https://adventofcode.com/2018/day/2) &rarr; [Solution](./day02/d02.py)
A string comparison problem where we want to find:
- In part 1, a checksum which is the product of:
  - the number of strings (box IDs) containing a letter exactly twice
  - the number of strings (box IDs) containing a letter exactly three times
- In part 2, the common letters between the only two correct box IDs that differ by exactly one character.

In part 1, `collections.Counter` is useful to count the occurrences of each letter in a string.\
In part 2, `itertools.combinations` can be useful to generate all pairs of box IDs. `zip` and `list` comprehension can be used to find the correct pair and their common letters.

## Day 3: [No Matter How You Slice It](https://adventofcode.com/2018/day/3) &rarr; [Solution](./day03/d03.py)
We have a list of rectangles defined by their position and size.\
In part 1, we need to find the area where the rectangles overlap.\
In part 2, we need to find the rectangle that does not overlap with any other.\
For today, the ad-hoc way of counting all the tiles covered by the rectangles works fine.\
For part 1, one can keep track of all the seen tiles and the overlapping tiles in two separate sets.\
For part 2, one can iterate through each rectangle and check if any of its tiles are in the overlapping set; the first rectangle that has no overlapping tiles is the non-overlapping one.

## Day 4: [Repose Record](https://adventofcode.com/2018/day/4) &rarr; [Solution](./day04/d04.py)
We have a list of guard shifts and when did they sleep and wake up.\
In part 1, we need to find the guard who sleeps the most and the minute they are most frequently asleep.\
In part 2, we need to find the guard who is most frequently asleep on the same minute.\
`collections.defaultdict` is useful to keep track of the minutes each guard is asleep.\
Then to answer the two parts, one need to apply different steps of finding the max value in the dictionary of sleep records, using `max(d, key=...)`.

### Bugs and issues:
* The input records must be sorted before processing, as the code assumes chronological order of the guard shifts.

## Day 5: [Alchemical Reduction](https://adventofcode.com/2018/day/5) &rarr; [Solution](./day05/d05.py)
We have an input polymer as a string of units (characters).\
Each pair of adjacent units of the same type but opposite polarity (uppercase vs lowercase) will be destroyed in a reaction, and this process continues until no more reactions can occur.\
In part 1, we need to fully react the polymer and find its length.\
In part 2, we need to find the shortest possible polymer by removing all units of one type and then fully reacting the polymer.

Part 1 can be solved in an ad-hoc way, but part 2 will take a long time that way.

### Optimization:
* As the reaction operation suggests, it can be implemented efficiently using a stack to keep track of the unit on top of the stack and react it with the incoming unit if they are of the same type but opposite polarity.

## Day 6: [Chronal Coordinates](https://adventofcode.com/2018/day/6) &rarr; [Solution](./day06/d06.py)
The first challenge of the year that needed some thinking.\
We have an input list of coordinates on a 2D plane.\
Each of these coordinates represents a point on the 2D plane, and each builds an area of points which are closer to it than to any other coordinate, considering Manhattan distance.\
In part 1, we need to find the size of the largest area that isn't infinite.\
An ad-hoc approach can solve part 1, but it requires careful handling to avoid counting infinite areas.\
For that I simply check if a point is on the boundary of the grid to determine if its area is infinite.\
In part 2, we need to find the size of the region containing all locations with a total distance to all coordinates less than a given limit.\
The ad-hoc approach can solve part 2 as well, but if you limit the search to the bounding box defined by the minimum and maximum coordinates, it will work efficiently.\
The input coordinates are defined in the way that the boundaries of the bounding box are far enough from the region of interest, ensuring that all relevant points are included within the bounding box.

## Day 7: [The Sum of Its Parts](https://adventofcode.com/2018/day/7) &rarr; [Solution](./day07/d07.py)
We have a list of before-after dependencies between steps.\
Altogether, they define a partial order of the steps.\
When multiple steps are possible, we pick the one that comes first alphabetically.\
In part 1, we need to find the order of steps that satisfies all dependencies.\
In part 2, we need to determine the time it takes for multiple workers to complete all steps, considering that each step takes a certain amount of time and workers can work in parallel.\
My implementation was to use sets to keep track of remaining and possible steps, and then select the next step based on the alphabetical order.\
For part 2, I used a dictionary to keep track of the workers and their current tasks, updating the time and assigning new tasks as workers became available.

## Day 8: [Memory Maneuver](https://adventofcode.com/2018/day/8) &rarr; [Solution](./day08/d08.py)
We are provided with a serialized tree structure in the input.\
Each node is represented by:
* Number of child nodes
* Number of metadata entries
* Serialized child nodes
* Metadata entries

This puzzle is mainly about parsing such tree and find two values:
* Part 1: Sum of all metadata entries
* Part 2: Value of the root node (calculated based on the values of its child nodes and metadata entries)

The trick here is to recursively parse the tree, keeping track of child nodes and metadata entries for each node.

## Day 9: [Marble Mania](https://adventofcode.com/2018/day/9) &rarr; [Solution](./day09/d09.py)
We have a game.\
Elves put marbles into a circle following specific rules.\
The operations are adding new marbles to the second space clockwise from the current marble, and removing marbles from the seventh space counter-clockwise when certain conditions are met.\
And finally find the winning score of the game.\
As the structure of the circle suggests, we need a doubly-linked-list to efficiently perform the insertions and removals at specific positions.\
And fortunately, Python's `collections.deque` provides an efficient way to implement a doubly-linked list.\
One can `append` and `pop` elements from both ends of the deque efficiently, plus rotate the deque to simulate the "current" marble concept.\
At first I implemented this using two dictionaries to simulate the linked list, one to keep the next pointers and one to keep the previous pointers; but the `deque` approach turned out to be much simpler and more efficient.

## Day 10: [The Stars Align](https://adventofcode.com/2018/day/10) &rarr; [Solution](./day10/d10.py)
We have a set of points with initial positions and velocities.\
At each iteration, the points move according to their velocities.\
We need to determine when the points align to form a recognizable pattern.\
My trick here was to find the number of 9-neighbor connected components. When this number drops below a certain threshold, it indicates that the points have aligned into a recognizable pattern.

## Day 11: [Chronal Charge](https://adventofcode.com/2018/day/11) &rarr; [Solution](./day11/d11.py)
## Day 12: [Subterranean Sustainability](https://adventofcode.com/2018/day/12) &rarr; [Solution](./day12/d12.py)

## Day 13: [Mine Cart Madness](https://adventofcode.com/2018/day/13) &rarr; [Solution](./day13/d13.py)
Simulating a set of carts on some track.\
They will select different routs on junctions (in turns), and crash if they collide.\
We need to find the first crash and the last remaining cart.\
A brute-force approach works fine here.\
The only problem I imagine can happen here is to forget moving the carts in the proper order.\
They have to be moved one by one, in the order of their position, not all at the same time.\
This changes the results.

### Bugs and issues:
* Stripping the input ruined the first line of the input; I need to remember to avoid stripping the input for map inputs like this.

## Day 14: [Chocolate Charts](https://adventofcode.com/2018/day/14) &rarr; [Solution](./day14/d14.py)
Expanding a list of numbers till a certain number of digits is reached.\
Nothing special here, just a simple loop.\
My implementation is brute-force and slow, but it works fine for the input (taking ~16 seconds).\
Using type casts between `int` and `str` was making the implementation simple here.

## Day 15: [Beverage Bandits](https://adventofcode.com/2018/day/15) &rarr; [Solution](./day15/d15.py)
Simulating a battle between elves and goblins.\
The battle is turn-based, and the units can move and attack.\
The main challenge in this problem was to read and understand the problem statement.\
There were some details to consider.\
The implementation of the operations in the "reading order" was easily done by always considering the adjacent cells in the order of "up, left, right, down".\
Even the concept of finding the in-range cells was simply applied if you find the shortest path to the closest enemy to take the first step towards it.

### Bugs and issues:
* Figuring out how to find the proper round number for the last round was a bit tricky.\
  Especially if you try to break the loop when the combat is over!\
  The proper way was to calculate the "outcome of the combat" right inside the loop and return it there.
* I had a disturbing bug in my implementation:\
  I was building the list of locations of the units, sorted in reading order, to handle the turns.\
  There were cases (only happening for the input, and not in samples) that the dead units' location were later occupied by other units, and when it was their turn I was further moving the new unit instead of skipping the dead one.\
  This literally took me days to fix! :sweat_smile:

## Day 16: [Chronal Classification](https://adventofcode.com/2018/day/16) &rarr; [Solution](./day16/d16.py)
Simulating a computer with some simple instructions to read and write from/to registers.\
Nothing challenging here, just a simple simulation and matching the instructions to the opcodes.


## Day 17: [Reservoir Research](https://adventofcode.com/2018/day/17) &rarr; [Solution](./day17/d17.py)
Simulating water flow in a grid of open and clay blocks.\
Though it took me a long while to solve this puzzle, the solution was simple eventually.\
The keys to solve this puzzle were:
* To quickly visualize the state and check the possible mistakes in the implementation.\
Since the input spans a large area, I had to save the state of the grid to a file and keep the file open in an editor to visualize the state, step by step.
* To create extra samples to cover the corner cases easier.\
The provided sample was too simple and did not cover corner cases happening in the input file.

## Day 18: [Settlers of The North Pole](https://adventofcode.com/2018/day/18) &rarr; [Solution](./day18/d18.py)
A cellular automaton problem.\
Each acre (cell) changes its state based on the states of its neighbors.\
Not much of a challenge here, just a simulation, with one optimization trick.

### Optimizations:
* In part 2, the simulation runs for a billion steps, which makes the simple brute-force approach too slow.\
  The trick is to find the cycle in the state of the grid and fast-forward to the final state.
* For easier handling of cells and their neighbors, I used a string to represent the grid, and I used a dictionary to store the indices of neighbors for each cell.

## Day 19: [Go With The Flow](https://adventofcode.com/2018/day/19) &rarr; [Solution](./day19/d19.py)
Emulating another assembly program (extension of Day 16), with jump command functionality.\
Part 1 was simple, just running the program and finding the value of a register.\
Part 2 was not tractable with the brute-force approach, so I had to translate the assembly code to higher levels and implement it in a more efficient way.\
Analyzing the assembly code, I found that it was calculating the sum of the divisors of a number.\
The input number is generated in a sub-routine (lines 17 afterwards), and the sum of its divisors is calculated in the main loop.

### Optimizations:
Simply let the sub-routine generate the number and save it in register #5.\
Then we can calculate the sum of the divisors of it in Python.

### Bugs and issues:
<b>Looking at the assembly code, I should be able to find the sub-routine part quickly and skip analyzing it.\
We always cal let that part run in the emulator and get the result.\
All we need to analyze is the main loop which is not running efficiently.</b>

## Day 20: [A Regular Map](https://adventofcode.com/2018/day/20) &rarr; [Solution](./day20/d20.py)
This puzzle was about passing through the input path and finding the farthest room from the starting point.\
They provided path is consists of a set of doors towards north, south, east or west.\
The also have branches, coded with parentheses.\
The key to the solution was:
* use a list (as a stack) to keep track of the position when we encounter a branch.
* use a dictionary to store the distance of each room from the starting point.

And the input being a `regex` was just a distraction, we really don't need to use `re` here; simply ignore `^` and `$` and use the input as is.

## Day 21: [Chronal Conversion](https://adventofcode.com/2018/day/21) &rarr; [Solution](./day21/d21.py)
Another assembly program to emulate.\
The main challenge here for me was to understand the problem statement.\
The long paragraph including the explanation of bitwise operations was all useless and distracting.\
In part 1, we need to find the minimum value of register 0 to halt the program.\
The solution is to have an analysis of the program, there is only one line accessing the register 0, and if the quality check in that line is met, the program halts.\
This way, all we need to do is to let the program run and reach to that line, then the value of the register which is getting compared to register 0 is the answer!\
In part 2, we need to find the last value of register 0 before the program repeats the halting condition.

## Optimization:
* For these types of assembly programs, it's usually a good idea to implement a line translator to convert the assembly code to a higher-level language, at least line by line.\
This way, we can analyze the code and find the purpose of the program more easily.
* <b>For the ad-hoc way of solving the problem, it's always better to use `pypy` instead of `python` for faster execution.</b>\
For my implementation, `pypy3` (71s) was about 8 times faster than `python3` (543s).

## Bugs and issues:
* <b>Understanding what is requested in the problem statement is the most important part of solving this puzzle.\
To me, this was the least understandable problem statement in all the puzzles I solved so far (2015-2023).</b>
* I spent some time trying to analyze the input program and solve it analytically, but I have up and went for the brute-force approach.

## Day 22: [Mode Maze](https://adventofcode.com/2018/day/22) &rarr; [Solution](./day22/d22.py)
A path-finding problem in a 2D grid.\
We have specific yet simple formulas to calculate the geological index, erosion level, and region type of each cell.\
In part 1, we need to calculate the risk level of the area from the starting point to the target point, by summing the region types of each cell.\
In part 2, we need to find the minimum time to reach the target point from the starting point, starting and ending with the equipment type of `torch`.\
There are some limitations of equipment in each region type, and we need to switch the equipment when entering a cell with a different region type, which takes 7 times of movement time.\
I solved this with two different approaches:
* A* search algorithm to find the shortest path to the target point.
* Dijkstra's algorithm to find the shortest path to the target point.

### Optimizations:
* One obvious optimization to calculate geological index, erosion levels, and the region types is to cache them.\
Either using dictionaries, or `@cache` decorator from `functools` module.

### Bugs and issues:
* <b>Another misreading of the problem input for me :sweat_smile: .\
For the recursive rule of the geological index calculation, I was using the geological index values of the reference cells instead of their erosion levels!.\
This was a big mistake and took me a while to figure out.</b>
* Since the cells are infinite, and in the puzzle input, `x` and `y` values are of different orders, one needs to expand the search area in both directions and with different factors, to ensure the `Dijkstra` algorithm finds the optimum shortest path.
* Using `@cache` is handy, but if it's using recursion and the input values are large, it can cause a stack overflow error.\
  In this case, it's better to fill the cache before using it.
* Solving this helped me find a bug in my A* search algorithm implementation :smile:.

## Day 23: [Experimental Emergency Teleportation](https://adventofcode.com/2018/day/23) &rarr; [Solution](./day23/d23.py)
A problem about handling manhattan distance ranges of a thousand of nanobots.\
We are provided a list of nanobots with their 3D positions and range value.\
The actual range of each nanobot are the points in the 3D space that are within the range of manhattan distance of the nanobot's position.\
In part 1, we need to find the nanobot with the largest range and count the number of nanobots in its range.\
In part 2, we need to find the point in the 3D space that is in the range of the maximum number of nanobots, and has the shortest manhattan distance to the origin.\
To solve this, I had to analyze how the 3D space of a nanobot's range looks like, and how to find the intersection of multiple ranges.\
It can be simply formulated as:
* `abs(x-x0) + abs(y-y0) + abs(z-z0) <= r`
But this cannot help to handle the intersection of multiple ranges.\
Apparently, each range is the volume between 8 planes:
* `(x-x0) + (y-y0) + (z-z0) = r` and `(x-x0) + (y-y0) + (z-z0) = -r`
* `(x-x0) + (y-y0) - (z-z0) = r` and `(x-x0) + (y-y0) - (z-z0) = -r`
* `(x-x0) - (y-y0) + (z-z0) = r` and `(x-x0) - (y-y0) + (z-z0) = -r`
* `-(x-x0) + (y-y0) + (z-z0) = r` and `-(x-x0) + (y-y0) + (z-z0) = -r`

To simplify the solution, we can transfer each bot's 4-D values, to a new space:
* `a = x + y + z`
* `b = x + y - z`
* `c = x - y + z`
* `d = -x + y + z`

This way, the range of each nanobot in the new representation will be:
* `a0-r <= a <= a0+r`
* `b0-r <= b <= b0+r`
* `c0-r <= c <= c0+r`
* `d0-r <= d <= d0+r`

And each bot's range can be represented by lower bounds (`a0-r, b0-r, c0-r, d0-r`) and upper bounds (`a0+r, b0+r, c0+r, d0+r`).\
The intersection of multiple ranges can be found by finding the maximum of the lower bounds and the minimum of the upper bounds.\
Now the problem is to search in the space of nanobots combinations and find the maximum number of nanobots in the intersection of their ranges.\
If any lower bound is greater than its corresponding upper bound, the intersection is empty and the combination is invalid.\
The rest is an optimized depth-first search to find the maximum number of nanobots in the intersection of their ranges.\
After expanding each state in the search space, we should check the current stack and eliminate the states that are a subset of the current state.\
We also need to keep track of the visited states and avoid visiting them again.\
For a more optimized solution, I used a binary representation of states and used bitwise operations to check if a nanobot is included in the state or not.

### Optimizations:
* <b>Looking at other people's solutions, I learned the inputs are in way you can easily solve this with a hack :smile:.\
  The solution is to find the min and max values of the of each nanobot's range's distance to the origin, the answer is among these values.\
  Evaluate the number of nanobots in the range of each value and find the maximum!\
  Runs in a fraction of a second!\
  This is something very important to keep in mind solving all other AoC puzzles!\
  Most probably is a big relaxing factor in the puzzle input that makes the best solution very quick even on a weak computer!</b>

## Day 24: [Immune System Simulator 20XX](https://adventofcode.com/2018/day/24) &rarr; [Solution](./day24/d24.py)
This one was a fight simulation problem.\
There are two armies of units, immune system and infection.\
Each unit has hit points, attack damage, attack type, initiative, and weaknesses and immunities.\
The challenge here was to understand the mechanics of the fight and implement it correctly.

### Bugs and issues:
There was one important point in part two: with some boosting values, the fight leads to a state that both armies have units and they cannot attack each other.\
This way, the termination condition should be modified and check if any damage occurred in the last round or not.

## Day 25: [Four-Dimensional Adventure](https://adventofcode.com/2018/day/25) &rarr; [Solution](./day25/d25.py)
This was actually finding the number of connected components in a graph.\
Each cell is a point in 4D space, and two cells are connected if their manhattan distance is less than or equal to 3.\
There are different ways to solve this, and I picked depth-first search.\
We need to keep track of the cells that are already connected to a constellation, and avoid visiting them again.
