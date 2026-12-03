import os.path

examples = [
"""#...#
.....
.....
.....
#...#""",

""".#..#
.....
.....
.#..#
.....""",

""".....
.....
.##..
.##..
.....""",

"""#.###
.##.#
##.##
.#.#.
.##.#
""",

"""#..#
.##.
.##.
#..#""",

"""#...#
.....
..#.#
.....
#.#.#""",

""".##..
.##.#
.....
#.##.
..##.""",

"""#.#.#
.....
#.#.#
.....
#.#.#""",

"""#####
#####
#####
#####
#####""",
]
# examples2 = ["rybryb", "vrvbvg", "groovyyoyo", "roygbvroygbvroygbv"]

def part1(input: str):
    forest = [[s == "#" for s in line.strip()] for line in input.splitlines()]
    # print(input)
    # print(forest)
    squares = 0
    for y, row in enumerate(forest):
        for x, tree in enumerate(row):
            if tree:
                for y2, row2 in enumerate(forest):
                    for x2, tree2 in enumerate(row2):
                        if x2 > x and y2 > y and x2 - x == y2 - y and tree2 and row[x2] and row2[x]:
                            # print((x, y), (x2, y2))
                            squares += 1

    print(squares, "\n")


def part2(input: str):
    pass

print("# Example")
print("## Part 1")
for example in examples:
    part1(example);
print()
# print("## Part 2")
# for example in examples2:
    # part2(example)
print()

print("# input.txt")
with open(os.path.join(os.path.dirname(__file__), "input.txt"), "r") as f:
    input = f.read()

print("## Part 1")
part1(input)
print()
print("## Part 2")
part2(input)
