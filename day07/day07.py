import os.path
from dataclasses import dataclass
from pydoc import resolve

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
    location: str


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
            instructions[location] = IsAt(location, coords=(x, y))
        elif "is between" in line:
            location, references = [s.strip() for s in line.split("is between")]
            a, b = [s.strip() for s in references.split("and")]
            instructions[location] = IsBetween(location, location1=a, location2=b)
        elif "from" in line:
            location, instruction = [s.strip() for s in line.split("is")]
            delta, reference = [s.strip() for s in instruction.split("from")]
            dx, dy = [int(v) for v in delta.split(",")]
            instructions[location] = IsFrom(location, delta=(dx, dy), from_location=reference)

    # print(instructions)

    def resolve(location: str) -> tuple[int, int]:
        match instructions[location]:
            case IsAt(coords=coords):
                return coords
            case IsFrom(delta=(dx, dy), from_location=from_location):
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
    instructions: list[Instruction] = []
    for line in input.strip().splitlines():
        if "is at" in line:
            location, coords = [s.strip() for s in line.split("is at")]
            x, y = [int(v) for v in coords.split(",")]
            instructions.append(IsAt(location, coords=(x, y)))
        elif "is between" in line:
            location, references = [s.strip() for s in line.split("is between")]
            a, b = [s.strip() for s in references.split("and")]
            instructions.append(IsBetween(location, location1=a, location2=b))
        elif "from" in line:
            location, instruction = [s.strip() for s in line.split("is")]
            delta, reference = [s.strip() for s in instruction.split("from")]
            dx, dy = [int(v) for v in delta.split(",")]
            instructions.append(IsFrom(location, delta=(dx, dy), from_location=reference))

    resolved_coords = {}
    unprocessed = instructions.copy()
    while unprocessed:
        remaining = []
        for instruction in unprocessed:
            match instruction:
                case IsAt(coords=coords):
                    resolved_coords[instruction.location] = coords
                case IsFrom(delta=(dx, dy), from_location=from_location):
                    if from_location in resolved_coords:
                        x, y = resolved_coords[from_location]
                        resolved_coords[instruction.location] = (x + dx, y + dy)
                    elif instruction.location in resolved_coords:
                        x, y = resolved_coords[instruction.location]
                        resolved_coords[from_location] = (x - dx, y - dy)
                    else:
                        remaining.append(instruction)
                case IsBetween(location1=a, location2=b):
                    if a in resolved_coords and b in resolved_coords:
                        ax, ay = resolved_coords[a]
                        bx, by = resolved_coords[b]
                        resolved_coords[instruction.location] = ((bx + ax) // 2, (by + ay) // 2)
                    elif a in resolved_coords and instruction.location in resolved_coords:
                        ax, ay = resolved_coords[a]
                        x, y = resolved_coords[instruction.location]
                        resolved_coords[b] = (2*x - ax, 2*y - ay)
                    elif b in resolved_coords and instruction.location in resolved_coords:
                        bx, by = resolved_coords[b]
                        x, y = resolved_coords[instruction.location]
                        resolved_coords[a] = (2*x - bx, 2*y - by)
                    else:
                        remaining.append(instruction)
                case _:
                    raise ValueError("unreachable")
        if len(remaining) == len(unprocessed):
            break
        unprocessed = remaining

    web = []
    frontier = ["X"]
    visited = set()
    while frontier:
        relevant = frontier.pop()
        if relevant in visited:
            continue
        visited.add(relevant)
        for instruction in instructions:
            match instruction:
                case IsAt(location) if location == relevant:
                    web.append(instruction)
                    frontier.append(location)
                case IsFrom(location, from_location=from_location) if (
                    location == relevant or from_location == relevant
                ):
                    web.append(instruction)
                    frontier.append(location)
                    frontier.append(from_location)
                case IsBetween(location, location1=a, location2=b) if (
                    location == relevant or a == relevant or b == relevant
                ):
                    web.append(instruction)
                    frontier.append(location)
                    frontier.append(a)
                    frontier.append(b)
    print("web", len(visited), "/", len(resolved_coords), len(resolved_coords.keys() & visited))

    # print(unprocessed)
    print("unknown", len(unprocessed), "X" in resolved_coords, "WNBTKP" in resolved_coords, "CVJS" in resolved_coords)
    # print("known", resolved_coords)



print("# Example")
print("## Part 1")
print(part1(example))
print()

print("# input.txt")
with open(os.path.join(os.path.dirname(__file__), "input.txt"), "r") as f:
    input = f.read()

print("## Part 1")
print(part1(input))
print()
print("## Part 2")
print(part2(input))
