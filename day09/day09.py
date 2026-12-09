import os.path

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

    return cost

def part2(input: str):
    return



print("# Example")
print("## Part 1")
print("### Example 1")
print(part1(example))
print()
print("### Example 2")
print(part1(example2))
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
