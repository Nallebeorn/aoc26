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
            light, dist = frontier.pop(0)
            if light not in dist_to_light:
                dist_to_light[light] = dist
                for next in lights[light]:
                    frontier.append((next, dist + 1))

    def find_center():
        for light in lights:
            if len({dist_from_corners[corner][light] for corner in corners}) == 1:
                return light

    square_size = max(
        max(dist for dist in distances.values())
        for distances in dist_from_corners.values()
    )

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
    #

    corners = [l for l, c in lights.items() if len(c) == 2]

    dists_from_light: dict[int, dict[int, int]] = {}

    for root in [solve_for] + corners:
        frontier = [(root, 0)]
        dist_to_light: dict[int, int] = {}
        dists_from_light[root] = dist_to_light

        while frontier:
            light, dist = frontier.pop(0)
            if light not in dist_to_light:
                dist_to_light[light] = dist
                for neighbour in lights[light]:
                    frontier.append((neighbour, dist + 1))

    def solve_for_light(light: int, known_coords: dict[int, tuple[int, int]]):
        dist_to_light = dists_from_light[light]
        solution: set[tuple[int, int]] = set()
        known_light = next(iter(known_coords))
        x1, y1 = known_coords[known_light]
        dist1 = dist_to_light[known_light]
        for dy in range(-dist1, dist1 + 1):
            for dx in range(-dist1, dist1 + 1):
                x, y = x1 + dx, y1 + dy
                if all(
                    abs(kx - x) + abs(ky - y) == dist_to_light[kl]
                    for kl, (kx, ky) in known_coords.items()
                ):
                    solution.add((x, y))

        return solution

    corner_solutions = [solve_for_light(corner, known_coords) for corner in corners]
    real_corner_coords = {}
    # print("solutions", corner_solutions[0])
    for x1, y1 in corner_solutions[0]:
        for corner2 in corner_solutions[1:]:
            for x2, y2 in corner2:
                if y1 == y2 and x1 != x2:
                    dx = abs(x2 - x1)
                    for corner3 in [c for c in corner_solutions[1:] if c != corner2]:
                        for x3, y3 in corner3:
                            if x3 == x1 and abs(y3 - y1) == dx:
                                for corner4 in [
                                    c
                                    for c in corner_solutions[1:]
                                    if c != corner2 and c != corner3
                                ]:
                                    for x4, y4 in corner4:
                                        if abs(x4 - x1) == dx and abs(y4 - y1) == dx:
                                            real_corner_coords = {
                                                corners[0]: (x1, y1),
                                                corners[corner_solutions.index(corner2)]: (x2, y2),
                                                corners[corner_solutions.index(corner3)]: (x3, y3),
                                                corners[corner_solutions.index(corner4)]: (x4, y4),
                                            }
                                            break

    # print("corner coords", real_corner_coords)

    # print("known", known_coords)
    # print("known+", known_coords | {corners[0]: next(iter(real_corner_coords))})
    solution = solve_for_light(solve_for, known_coords | real_corner_coords)

    # square_size = max(max(dist for dist in distances.values()) for distances in dist_from_corners.values())

    # print(corners)
    # print(square_size)
    # print(dist_to_light)
    # print(solution, len(solution))
    assert len(solution) == 1
    return ",".join(str(v) for v in solution.pop())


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
