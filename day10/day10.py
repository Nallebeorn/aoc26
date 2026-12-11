from collections import deque
import heapq
import os.path
import time
from math import prod

example = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################"""

def solve_region(region):
    height = len(region)
    width = len(region[0])
    crystals = [False] * width * height
    robots = []
    shelters = []
    for y, row in enumerate(region):
        for x, c in enumerate(row):
            crystals[y * width + x] = c == "#"
            if c == "@":
                robots.append((x, y))
            elif c == "S":
                shelters.append((x, y))

    def heuristic(robot, shelter):
        rx, ry = robot
        sx, sy = shelter
        return abs(rx - sx) + abs(ry - sy)

    def can_move_to(pos):
        x, y = pos
        return not crystals[y * width + x]

    def solve_robot(robot, shelter):
        frontier = []
        heapq.heappush(frontier, (robot, 0))
        shortest_path_at = {robot: 0}
        while frontier:
            (x, y), _priority = heapq.heappop(frontier)

            if (x, y) == shelter:
                return shortest_path_at[(x, y)]

            for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                new_pos = (x + dx, y + dy)
                if not can_move_to(new_pos):
                    continue
                new_cost = shortest_path_at[(x, y)] + 1


                if new_pos not in shortest_path_at or new_cost < shortest_path_at[new_pos]:
                    shortest_path_at[new_pos] = new_cost
                    heapq.heappush(frontier, (new_pos, new_cost + heuristic(new_pos, shelter)))

        raise ValueError("Failed to find path")

    return sum(solve_robot(robot, shelter) for robot, shelter in zip(robots, shelters))

def solve_region_broadcast(region):
    t0 = time.perf_counter();

    height = len(region)
    width = len(region[0])
    crystals = [False] * width * height
    robot_starts = []
    shelters = []
    for y, row in enumerate(region):
        for x, c in enumerate(row):
            crystals[y * width + x] = c == "#"
            if c == "@":
                robot_starts.append((x, y))
            elif c == "S":
                shelters.append((x, y))
    # def heuristic(robots):
        # return min(solve_robot(robot, shelter) for robot, shelter in zip(robots, shelters))

    def can_move_to(pos):
        x, y = pos
        return not crystals[y * width + x]

    dist_from_goal = {}
    bfs = deque((x, y, 0) for x, y in shelters)
    while bfs:
        x, y, dist = bfs.popleft()
        dist_from_goal[(x, y)] = dist

        for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            newx, newy = x + dx, y + dy
            if (newx, newy) not in dist_from_goal and can_move_to((newx, newy)):
                bfs.append((newx, newy, dist + 1))

    def heuristic(robots):
        return max(dist_from_goal[(x, y)] for x, y in robots)

    def tiebreaker(robots):
        return sum(dist_from_goal[(x, y)] for x, y in robots)

    frontier = []
    heapq.heappush(frontier, (0, 0, tuple(robot_starts)))
    shortest_path_at = {tuple(robot_starts): 0}
    while frontier:
        _priority, _tiebreaker, robots = heapq.heappop(frontier)

        if all(pos == shelter for pos, shelter in zip(robots, shelters)):
            print(shortest_path_at[robots])
            print(f"took {time.perf_counter()-t0:.4f}s")
            return shortest_path_at[robots]

        for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            new_robots = tuple(
                (x + dx, y + dy) if can_move_to((x + dx, y + dy)) else (x, y)
                for x, y in robots
            )
            if new_robots == robots:
                continue
            new_cost = shortest_path_at[robots] + 1

            if new_robots not in shortest_path_at or new_cost < shortest_path_at[new_robots]:
                shortest_path_at[new_robots] = new_cost
                heapq.heappush(frontier, (new_cost + heuristic(new_robots), tiebreaker(robots), new_robots))

    raise ValueError("Failed to find path")

    # return sum(solve_robot(robot, shelter) for robot, shelter in zip(robots, shelters))

def part1(input: str):
    regions =  [region.strip().splitlines() for region in input.split("\n\n")]
    return prod(solve_region(region) for region in regions)


def part2(input: str):
    regions =  [region.strip().splitlines() for region in input.split("\n\n")]
    return prod(solve_region_broadcast(region) for region in regions)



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


# 100 000 000 000 000
