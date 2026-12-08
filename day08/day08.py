import os.path
from dataclasses import dataclass
from pydoc import resolve

example = """Seed: abcde
Password start: 60
Password length: 8"""


def part1(input: str):
    lines = input.strip().splitlines()
    seed = lines[0].split()[-1]
    pass_start = int(lines[1].split()[-1]) - 1
    pass_length = int(lines[2].split()[-1])
    # print(seed, pass_start, pass_length)

    required_len = pass_start + pass_length
    string = seed
    n = 1
    while len(string) < required_len:
        n0 = n -1
        string = string + string[n0:n0+n][::-1]
        # print(string)
        n += 1

    return string[pass_start:pass_start+pass_length]

def part2(input: str):
    lines = input.strip().splitlines()
    seed = lines[0].split()[-1]
    pass_start = int(lines[1].split()[-1]) - 1# + 100000000000000
    pass_length = int(lines[2].split()[-1])
    # print(seed, pass_start, pass_length)

    def resolve_char(i: int) -> str:
        if i < len(seed):
            return seed[i]
        return "" # how to derive?



print("# Example")
print("## Part 1")
print(part1(example))
print()
print("## Part 2")
print(part2(example))
print()

print("# input.txt")
with open(os.path.join(os.path.dirname(__file__), "input.txt"), "r") as f:
    input = f.read()

print("## Part 1")
print(part1(input))
print()
print("## Part 2")
# print(part2(input))


# 100 000 000 000 000
