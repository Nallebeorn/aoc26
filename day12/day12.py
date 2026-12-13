import heapq
import os.path
import time

example = """Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##"""

RIGHT, UP, LEFT, DOWN = 0, 1, 2, 3
directions = [RIGHT, UP, LEFT, DOWN]
delta = ((1, 0), (0, -1), (-1, 0), (0, 1))

def opposite(dir: int):
    return (dir + 2) % 4

def part1(input: str):
    recursive_maps = {}
    mundane_maps = {}
    size = 0
    for room in input.split("\n\n\n"):
        label, recursive_diagram, mundane_diagram = room.split("\n\n")
        room_name = label.removeprefix('Room "').removesuffix('":')
        recursive_maps[room_name] = [s for line in recursive_diagram.splitlines() for s in line]
        mundane_maps[room_name] = [s == "#" for line in mundane_diagram.splitlines() for s in line]
        size = len(recursive_diagram.splitlines())

    opening = [(size - 1, size // 2), (size // 2, 0), (0, size // 2), (size // 2, size - 1)]

    memo = {}

    def in_bounds(x, y):
        return x >= 0 and y >= 0 and x < size and y < size

    def mundane_astar(room: str, from_dir: int, to_dir: int):
        memo_key = (room, from_dir, to_dir, 0)
        if memo_key in memo:
            return memo[memo_key]

        start = opening[from_dir]
        goal_x = opening[to_dir][0]
        room_map = mundane_maps[room]

        def heuristic(x, y):
            return abs(goal_x - x)

        frontier = []
        heapq.heappush(frontier, (0, start))
        shortest_path_to = {start: 0}
        while frontier:
            _priority, (x, y) = heapq.heappop(frontier)

            if (x, y) == goal_x:
                memo[memo_key] = shortest_path_to[(x, y)] + 2
                return shortest_path_to[(x, y)] + 2

            for dx, dy in (delta[dir] for dir in directions):
                newx, newy = x + dx, y + dy
                if in_bounds(newx, newy) and not room_map[newy * size + newx]:
                    new_cost = shortest_path_to[(x, y)] + 1
                    if (newx, newy) not in shortest_path_to or new_cost < shortest_path_to[(newx, newy)]:
                        shortest_path_to[(newx, newy)] = new_cost
                        heapq.heappush(frontier, (new_cost + heuristic(newx, newy), (newx, newy)))

        return -1


    def recursive_astar(room: str, from_dir: int, to_dir: int, level: int):
        if level == 0:
            return mundane_astar(room, from_dir, to_dir)

        memo_key = (room, from_dir, to_dir, level)
        if memo_key in memo:
            return memo[memo_key]

        start = opening[from_dir]
        goal_x = opening[to_dir][0]
        room_map = recursive_maps[room]

        def heuristic(xx, yy):
            return abs(goal_x - xx) * (5 ** level)

        frontier = []
        heapq.heappush(frontier, (0, start, from_dir, room))
        shortest_path_to = {start: 0}
        while frontier:
            _priority, (x, y), fromdir, path = heapq.heappop(frontier)

            if x == goal_x:
                memo[memo_key] = shortest_path_to[(x, y)]
                return (shortest_path_to[(x, y)], path)

            for dir in directions:
                dx, dy = delta[dir]
                newx, newy = x + dx, y + dy
                if in_bounds(newx, newy):
                    new_room = room_map[newy * size + newx]
                    current_room = room_map[y * size + x]
                    movement_cost = recursive_astar(current_room, fromdir, dir, level - 1)
                    if isinstance(movement_cost, tuple):
                        movement_cost = movement_cost[0]
                    if movement_cost != -1:
                        new_cost = shortest_path_to[(x, y)] + movement_cost
                        if (newx, newy) not in shortest_path_to or new_cost < shortest_path_to[(newx, newy)]:
                            shortest_path_to[(newx, newy)] = new_cost
                            heapq.heappush(frontier, (new_cost + heuristic(newx, newy), (newx, newy), opposite(dir), path + new_room))

        return -1

    return recursive_astar("T", LEFT, RIGHT, 1)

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
# print(part1(input))
print()
print("## Part 2")
print(part2(input))


# 100 000 000 000 000
