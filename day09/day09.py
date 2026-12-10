import os.path
import time

example = """...#..
......
F...F.
L..7..
......
...#.."""

example2 = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""

RIGHT = 0
UP = 1
LEFT = 2
DOWN = 3

delta = ((1, 0), (0, -1), (-1, 0), (0, 1))
dirs = [RIGHT, UP, LEFT, DOWN]

connections = {
    "#": frozenset(),
    "|": frozenset({UP, DOWN}),
    "-": frozenset({RIGHT, LEFT}),
    "F": frozenset({DOWN, RIGHT}),
    "7": frozenset({DOWN, LEFT}),
    "L": frozenset({UP, RIGHT}),
    "J": frozenset({UP, LEFT}),
}

tile_by_connections = {dirs: tile for tile, dirs in connections.items()}

cost_by_tile = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

def opposite(dir: int) -> int:
    return (dir + 2) % 4


def part1(input: str):
    board = [list(line.strip()) for line in input.strip().splitlines()]
    width = len(board[0])
    height = len(board)

    def can_connect(from_x: int, from_y: int, dir: int) -> bool:
        dx, dy = delta[dir]
        x, y = (from_x + dx, from_y + dy)
        if x < 0 or x >= width or y < 0 or y >= height:
            return False
        tile = board[y][x]
        return tile == "." or opposite(dir) in connections[tile]

    def must_connect(from_x: int, from_y: int, dir: int) -> bool:
        dx, dy = delta[dir]
        x, y = (from_x + dx, from_y + dy)
        if x < 0 or x >= width or y < 0 or y >= height:
            return False
        tile = board[y][x]
        return tile != "." and opposite(dir) in connections[tile]


    has_made_progress = True
    while has_made_progress:
        has_made_progress = False
        # print("\n".join("".join(row) for row in board), "\n")

        def set_tile(x: int, y: int, new_tile: str):
            nonlocal has_made_progress
            if board[y][x] != new_tile:
                has_made_progress = True
            board[y][x] = new_tile

        for y, row in enumerate(board):
            for x, tile in enumerate(row):
                if tile == ".":
                    possible_dirs = frozenset({dir for dir in dirs if can_connect(x, y, dir)})
                    if len(possible_dirs) == 2:
                        set_tile(x, y, tile_by_connections[possible_dirs])

                    required_dirs = frozenset({dir for dir in dirs if must_connect(x, y, dir)})
                    if len(required_dirs) == 2:
                        set_tile(x, y, tile_by_connections[required_dirs])

    cost = 0
    for y, row in enumerate(board):
        for x, tile in enumerate(row):
            if tile in cost_by_tile:
                cost += cost_by_tile[tile] * (1 + x * 1000 + y)

    damaged_traces = [tile for row in board for tile in row if tile == "."]
    print(len(damaged_traces))

    return cost

def part2(input: str):
    board = [list(line.strip()) for line in input.strip().splitlines()]
    width = len(board[0])
    height = len(board)

    def can_connect(from_x: int, from_y: int, dir: int) -> bool:
        dx, dy = delta[dir]
        x, y = (from_x + dx, from_y + dy)
        if x < 0 or x >= width or y < 0 or y >= height:
            return False
        tile = board[y][x]
        return tile == "." or opposite(dir) in connections[tile]

    def must_connect(from_x: int, from_y: int, dir: int) -> bool:
        dx, dy = delta[dir]
        x, y = (from_x + dx, from_y + dy)
        if x < 0 or x >= width or y < 0 or y >= height:
            return False
        tile = board[y][x]
        return tile != "." and opposite(dir) in connections[tile]


    has_made_progress = True
    while has_made_progress:
        has_made_progress = False
        # print("\n".join("".join(row) for row in board), "\n")

        def set_tile(x: int, y: int, new_tile: str):
            nonlocal has_made_progress
            if board[y][x] != new_tile:
                has_made_progress = True
            board[y][x] = new_tile

        for y, row in enumerate(board):
            for x, tile in enumerate(row):
                if tile == ".":
                    possible_dirs = frozenset({dir for dir in dirs if can_connect(x, y, dir)})
                    if len(possible_dirs) == 2:
                        set_tile(x, y, tile_by_connections[possible_dirs])

                    required_dirs = frozenset({dir for dir in dirs if must_connect(x, y, dir)})
                    if len(required_dirs) == 2:
                        set_tile(x, y, tile_by_connections[required_dirs])

    def board_with_tile(old_board, x: int, y: int, new_tile: str):
        new_board = [row[:] for row in old_board]
        new_board[y][x] = new_tile
        return new_board

    def find_solution():
        startx, starty, start_tile = next((x, y, tile) for y, row in enumerate(board) for x, tile in enumerate(row) if tile not in ["#", "."])
        start_dir: int = next(iter(connections[start_tile]))
        dx, dy = delta[start_dir]
        frontier = [(board, startx + dx, starty + dy, opposite(start_dir), set())]
        print(startx, starty, start_tile, start_dir)
        while frontier:
            current_board, x, y, from_dir, visited = frontier.pop()
            current_tile = current_board[y][x]
            possible_dirs = {}
            if current_tile != ".":
                possible_dirs = {dir for dir in connections[current_tile] if dir != from_dir}
            else:
                possible_dirs = {dir for dir in dirs if dir != from_dir and must_connect(x, y, dir)}
                if not possible_dirs:
                    possible_dirs = {dir for dir in dirs if dir != from_dir and can_connect(x, y, dir)}

            for dir in possible_dirs:
                dx, dy = delta[dir]
                new_board = board_with_tile(
                    current_board,
                    x,
                    y,
                    tile_by_connections[frozenset({dir, from_dir})],
                )

                newx, newy = x + dx, y + dy

                # print("\n".join("".join(row) for row in new_board), "\n")

                if newx == startx and newy == starty:
                    print("start")
                    if len([tile for row in new_board for tile in row if tile == "."]) == 0:
                        return new_board
                elif (newx, newy) not in visited:
                    frontier.append(
                        (
                            new_board,
                            x + dx,
                            y + dy,
                            opposite(dir),
                            visited | {(newx, newy)}
                        )
                    )

    t0 = time.perf_counter()
    solved_board = find_solution()
    elapsed = time.perf_counter() - t0
    print(f"took {elapsed:.4f}s")

    assert solved_board

    cost = 0
    for y, row in enumerate(solved_board):
        for x, tile in enumerate(row):
            if tile in cost_by_tile:
                cost += cost_by_tile[tile] * (1 + x * 1000 + y)

    damaged_traces = [tile for row in solved_board for tile in row if tile == "."]
    print(len(damaged_traces))

    return cost



print("# Example")
print("## Part 1")
print("### Example 1")
print(part1(example))
print()
print("### Example 2")
print(part1(example2))
print()
print("## Part 2")
print("### Example 1")
print(part2(example))
print()
print("### Example 2")
print(part2(example2))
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
