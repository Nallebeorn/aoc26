import os.path

examples = ["obbvb", "roygbv", "vbgyor", "vvvvvv"]
examples2 = ["rybryb", "vrvbvg", "groovyyoyo", "roygbvroygbvroygbv"]

def part1(input: str):
    pattern = "roygbv"
    modulo = len(pattern)

    curr_idx = 0
    distance = 0
    for waypoint in input.strip():
        next_idx = pattern.index(waypoint)
        if next_idx <= curr_idx:
            next_idx += modulo
        distance += next_idx - curr_idx
        curr_idx = next_idx % modulo

    print(distance)


def part2(input: str):
    pattern = "roygbv"
    modulo = len(pattern)
    program = [pattern.index(waypoint) for waypoint in input.strip()]

    curr_waypoint = 0
    curr_dist = 0
    while program:
        best_pos = 0
        best_dist = 0
        for i, waypoint in enumerate(program):
            if waypoint <= curr_waypoint:
                waypoint += modulo
            dist = waypoint - curr_waypoint
            if dist > best_dist:
                best_pos, best_dist = i, dist

        curr_dist += best_dist
        curr_waypoint = program[best_pos] % modulo
        del program[best_pos]

    print(curr_dist)

print("# Example")
print("## Part 1")
for example in examples:
    part1(example);
print()
print("## Part 2")
for example in examples2:
    part2(example)
print()

print("# input.txt")
with open(os.path.join(os.path.dirname(__file__), "input.txt"), "r") as f:
    input = f.read()

print("## Part 1")
part1(input)
print()
print("## Part 2")
part2(input)
