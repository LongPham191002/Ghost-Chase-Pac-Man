
from dataclasses import dataclass
from typing import FrozenSet, Tuple, Optional
# Kich thuoc ban do
ROWS = 10
COLS = 10

Position = Tuple[int, int]


# Ban do ban dau
# # = Tuong
# . = Thuc an
# C = Pac-Man
# G = Ghost
# P = Power-up
# space = O trong

DEFAULT_MAP = [
    "##########",
    "#C...#...#",
    "#.#..#.#.#",
    "#.#......#",
    "#...##...#",
    "###......#",
    "#..G.....#",
    "#.#..#.#.#",
    "#....P...#",
    "##########",
]


@dataclass(frozen=True)
class Board:
    rows: int
    cols: int
    walls: FrozenSet[Position]
    foods: FrozenSet[Position]
    pacman_start: Position
    ghost_starts: Tuple[Position, ...]
    powerup_start: Optional[Position]

def create_board(map_data=DEFAULT_MAP):

    if len(map_data) != ROWS:
        raise ValueError("Ban do phai co 10 hang!")

    if any(len(row) != COLS for row in map_data):
        raise ValueError("Moi hang phai co 10 cot!")

    walls = set()
    foods = set()
    pacman_positions = []
    ghost_positions = []
    powerup_positions = []

    valid_symbols = {"#", ".", "C", "G", "P", " "}

    for r, row in enumerate(map_data):

        for c, symbol in enumerate(row):

            if symbol not in valid_symbols:
                raise ValueError(
                    f"Ky tu khong hop le: {symbol}"
                )

            position = (r, c)

            if symbol == "#":
                walls.add(position)

            elif symbol == ".":
                foods.add(position)

            elif symbol == "C":
                pacman_positions.append(position)

            elif symbol == "G":
                ghost_positions.append(position)

            elif symbol == "P":
                powerup_positions.append(position)

    if len(pacman_positions) != 1:
        raise ValueError("Ban do phai co dung 1 Pac-Man!")

    if not 1 <= len(ghost_positions) <= 2:
        raise ValueError("Can co 1 hoac 2 Ghost!")

    if len(powerup_positions) > 1:
        raise ValueError("Chi duoc co toi da 1 Power-up!")

    return Board(
        rows=ROWS,
        cols=COLS,
        walls=frozenset(walls),
        foods=frozenset(foods),
        pacman_start=pacman_positions[0],
        ghost_starts=tuple(ghost_positions),
        powerup_start=(
            powerup_positions[0]
            if powerup_positions else None
        )
    )


def is_walkable(board, position):
    r, c = position

    if not (0 <= r < board.rows):
        return False

    if not (0 <= c < board.cols):
        return False

    return position not in board.walls


def get_neighbors(board, position):

    r, c = position

    directions = [
        (-1, 0),  # UP
        (1, 0),   # DOWN
        (0, -1),  # LEFT
        (0, 1),   # RIGHT
    ]

    neighbors = []

    for dr, dc in directions:

        new_position = (r + dr, c + dc)

        if is_walkable(board, new_position):
            neighbors.append(new_position)

    return neighbors


def print_board(board):

    print("\nGHOST CHASE - GAME BOARD\n")

    for r in range(board.rows):

        line = ""

        for c in range(board.cols):

            pos = (r, c)

            if pos in board.walls:
                symbol = "#"

            elif pos == board.pacman_start:
                symbol = "C"

            elif pos in board.ghost_starts:
                symbol = "G"

            elif pos == board.powerup_start:
                symbol = "P"

            elif pos in board.foods:
                symbol = "."

            else:
                symbol = " "

            line += symbol

        print(line)

    print("\nTong so thuc an:", len(board.foods))
    print("Tong so Ghost:", len(board.ghost_starts))
    print("Pac-Man:", board.pacman_start)
    print("Ghost:", board.ghost_starts)
    print("Power-up:", board.powerup_start)
