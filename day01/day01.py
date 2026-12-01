import os.path

example = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

def solve(input: str, reverse: bool):
    numbers = [int(line) for line in input.splitlines()];
    counts: dict = {}
    for id in numbers:
        if not id in counts:
            counts[id] = 0
        counts[id] += 1
    top_counts = sorted(counts.items(), key = lambda x: x[1], reverse=reverse)[:3]
    print(top_counts)
    result = 1
    for id, _ in top_counts:
        result *= id
    print(result)

def part1(input: str):
    solve(input, True)

def part2(input: str):
    solve(input, False)

print("# Example")
print("## Part 1")
part1(example);
print()
print("## Part 2")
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
