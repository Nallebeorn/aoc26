import os.path

examples = ["obbvb", "roygbv", "vbgyor", "vvvvvv"]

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
    pass

print("# Example")
print("## Part 1")
for example in examples:
    part1(example);
print()
print("## Part 2")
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
