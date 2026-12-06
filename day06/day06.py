import os.path

example = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""


def part1(input: str):
    manual = [
        (int(a), [int(bb) for bb in b.split(",")])
        for a, b in (line.split("-") for line in input.strip().splitlines())
    ]
    # print(manual)
    lights: dict[int, set[int]] = {}
    for id, connections in manual:
        for to_id in connections:
            lights.setdefault(id, set()).add(to_id)
            lights.setdefault(to_id, set()).add(id)
    # print(lights)
    corners = [l for l, c in lights.items() if len(c) == 2]
    dist_from_corners: dict[int, dict[int, int]] = {}
    for corner in corners:
        frontier = [(corner, 0)]
        dist_to_light: dict[int, int] = {}
        dist_from_corners[corner] = dist_to_light

        while frontier:
            light, dist = frontier.pop()
            if light not in dist_to_light or dist < dist_to_light[light]:
                dist_to_light[light] = dist
                for next in lights[light]:
                    frontier.append((next, dist + 1))

    def find_center():
        for light in lights:
            if len({dist_from_corners[corner][light] for corner in corners}) == 1:
                return light

    square_size = max(max(dist for dist in distances.values()) for distances in dist_from_corners.values())

    # print(corners)
    # print("size", square_size)
    # print(dist_from_corners)
    return find_center()


def part2(input: str, known_coords: dict[int, tuple[int, int]], solve_for: int):
    manual = [
        (int(a), [int(bb) for bb in b.split(",")])
        for a, b in (line.split("-") for line in input.strip().splitlines())
    ]
    # print(manual)
    lights: dict[int, set[int]] = {}
    for id, connections in manual:
        for to_id in connections:
            lights.setdefault(id, set()).add(to_id)
            lights.setdefault(to_id, set()).add(id)
    # print(lights)
    frontier = [(solve_for, 0)]
    dist_to_light: dict[int, int] = {}

    while frontier:
        light, dist = frontier.pop()
        if light not in dist_to_light or dist < dist_to_light[light]:
            dist_to_light[light] = dist
            for neighbour in lights[light]:
                frontier.append((neighbour, dist + 1))

    solution = []
    x1, y1 = known_coords[1]
    dist1 = dist_to_light[1]
    x2, y2 = known_coords[2]
    x3, y3 = known_coords[3]
    for dy in range(-dist1, dist1 + 1):
        for dx in range(-dist1, dist1 + 1):
            x, y = x1 + dx, y1 + dy
            if (
                abs(x1 - x) + abs(y1 - y) == dist_to_light[1]
                and abs(x2 - x) + abs(y2 - y) == dist_to_light[2]
                and abs(x3 - x) + abs(y3 - y) == dist_to_light[3]
            ):
                solution.append((x, y))

    # square_size = max(max(dist for dist in distances.values()) for distances in dist_from_corners.values())

    # print(corners)
    # print(square_size)
    # print(dist_to_light)
    print(solution, len(solution))
    print([dist_to_light[1], dist_to_light[2], dist_to_light[3]])
    return ",".join(str(v) for v in solution[0])


print("# Example")
print("## Part 1")
print(part1(example))
print()
print("## Part 2")
print(part2(example, {1: (11, 20), 2: (10, 22), 3: (12, 20)}, 7))
print()

print("# input.txt")
with open(os.path.join(os.path.dirname(__file__), "input.txt"), "r") as f:
    input = f.read()

print("## Part 1")
print(part1(input))
print()
print("## Part 2")
print(part2(input, {1: (47, 30), 2: (29, 59), 3: (56, 35)}, 2026))
