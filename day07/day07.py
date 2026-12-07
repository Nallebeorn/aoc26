from dataclasses import dataclass
import os.path

example = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""

@dataclass
class Instruction:
    pass

@dataclass
class IsAt(Instruction):
    coords: tuple[int, int]

@dataclass
class IsFrom(Instruction):
    delta: tuple[int, int]
    from_location: str

@dataclass
class IsBetween(Instruction):
    location1: str
    location2: str

def part1(input: str):
    instructions: dict[str, Instruction] = {}
    for line in input.strip().splitlines():
        if "is at" in line:
            location, coords = [s.strip() for s in line.split("is at")]
            x, y = [int(v) for v in coords.split(",")]
            instructions[location] = IsAt(coords=(x, y))
        elif "is between" in line:
            location, references = [s.strip() for s in line.split("is between")]
            a, b = [s.strip() for s in references.split("and")]
            instructions[location] = IsBetween(location1=a, location2=b)
        elif "from" in line:
            location, instruction = [s.strip() for s in line.split("is")]
            delta, reference = [s.strip() for s in instruction.split("from")]
            dx, dy = [int(v) for v in delta.split(",")]
            instructions[location] = IsFrom(delta=(dx, dy), from_location=reference)

    # print(instructions)

    def resolve(location: str) -> tuple[int, int]:
         match instructions[location]:
            case IsAt(coords=coords):
                return coords
            case IsFrom(delta=(dx,dy), from_location=from_location):
                x, y = resolve(from_location)
                return (x + dx, y + dy)
            case IsBetween(location1=a, location2=b):
                x1, y1 = resolve(a)
                x2, y2 = resolve(b)
                return ((x2 + x1) // 2, (y2 + y1) // 2)
            case _:
                raise ValueError("unreachable")

    shovel_coords = resolve("SHOVEL")
    return ",".join(str(v) for v in shovel_coords)


def part2(input: str):
    return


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
print(part2(input))
