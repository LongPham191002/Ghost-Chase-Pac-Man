
from dataclasses import dataclass
from typing import Optional, Set, Tuple

from game.board import Board, Position, get_neighbors


# Cac hanh dong di chuyen
ACTIONS = {
    "UP": (-1, 0),
    "DOWN": (1, 0),
    "LEFT": (0, -1),
    "RIGHT": (0, 1),
}


# Quy tac diem ban dau
FOOD_SCORE = 10
POWERUP_SCORE = 50
GHOST_SCORE = 100
MOVE_COST = -1
DEATH_PENALTY = -100

# So luot Power-up co hieu luc
POWERUP_DURATION = 5


@dataclass
class GameState:
    pacman: Position
    ghosts: Tuple[Position, ...]
    foods: Set[Position]

    powerup_pos: Optional[Position]
    powerup_active: bool
    powerup_timer: int

    score: int
    turns: int
    status: str
    message: str


def create_game(board: Board) -> GameState:
    """Tao trang thai ban dau cua game."""

    return GameState(
        pacman=board.pacman_start,
        ghosts=board.ghost_starts,
        foods=set(board.foods),
        powerup_pos=board.powerup_start,
        powerup_active=False,
        powerup_timer=0,
        score=0,
        turns=0,
        status="PLAYING",
        message="Game started"
    )


def move_position(position: Position, action: str) -> Position:
    """Tinh vi tri moi theo hanh dong."""

    if action not in ACTIONS:
        return position

    dr, dc = ACTIONS[action]

    return (
        position[0] + dr,
        position[1] + dc
    )


def move_entity(
    board: Board,
    position: Position,
    action: str
) -> Position:
    """Di chuyen mot nhan vat neu nuoc di hop le."""

    new_position = move_position(position, action)

    if new_position in get_neighbors(board, position):
        return new_position

    return position


def collect_items(state: GameState):
    """Xu ly Pac-Man an thuc an va Power-up."""

    # An thuc an
    if state.pacman in state.foods:
        state.foods.remove(state.pacman)
        state.score += FOOD_SCORE
        state.message = "Pac-Man collected food!"

    # An Power-up
    if state.powerup_pos == state.pacman:
        state.powerup_pos = None
        state.powerup_active = True
        state.powerup_timer = POWERUP_DURATION
        state.score += POWERUP_SCORE
        state.message = "POWER-UP ACTIVATED!"


def resolve_collisions(
    board: Board,
    state: GameState
):
    """Xu ly khi Pac-Man va Ghost o cung mot o."""

    new_ghosts = list(state.ghosts)

    for index, ghost in enumerate(new_ghosts):

        if state.pacman == ghost:

            if state.powerup_active:
                state.score += GHOST_SCORE

                # Ghost bi bat se quay ve vi tri ban dau
                new_ghosts[index] = board.ghost_starts[index]

                state.message = "Pac-Man caught a Ghost!"

            else:
                state.score += DEATH_PENALTY
                state.status = "LOST"
                state.message = "Pac-Man was caught!"

                state.ghosts = tuple(new_ghosts)
                return

    state.ghosts = tuple(new_ghosts)


def check_game_over(state: GameState):
    """Kiem tra dieu kien thang/thua."""

    if state.status == "LOST":
        return

    if len(state.foods) == 0:
        state.status = "WON"
        state.message = "YOU WIN!"


def step_turn(
    board: Board,
    state: GameState,
    pacman_action: str,
    ghost_actions: Tuple[str, ...]
):
    """
    Thuc hien mot luot:
    1. Pac-Man di chuyen
    2. Pac-Man an vat pham
    3. Ghost di chuyen
    4. Xu ly va cham
    5. Cap nhat diem va trang thai
    """

    if state.status != "PLAYING":
        return state

    # Tru diem moi luot
    state.score += MOVE_COST
    state.turns += 1
    state.message = "Turn completed"

    # 1. Pac-Man di chuyen
    state.pacman = move_entity(
        board,
        state.pacman,
        pacman_action
    )

    # 2. Thu thap vat pham
    collect_items(state)

    # Kiem tra thang sau khi an het thuc an
    check_game_over(state)

    if state.status != "PLAYING":
        return state

    # 3. Ghost di chuyen
    new_ghosts = []

    for index, ghost in enumerate(state.ghosts):

        if index < len(ghost_actions):
            action = ghost_actions[index]
        else:
            action = "UP"

        new_ghost = move_entity(
            board,
            ghost,
            action
        )

        new_ghosts.append(new_ghost)

    state.ghosts = tuple(new_ghosts)

    # 4. Xu ly va cham
    resolve_collisions(board, state)

    # 5. Cap nhat thoi gian Power-up
    if state.powerup_active:
        state.powerup_timer -= 1

        if state.powerup_timer <= 0:
            state.powerup_active = False
            state.powerup_timer = 0

    # 6. Kiem tra ket thuc
    check_game_over(state)

    return state


def print_game_state(state: GameState):
    """Hien thi trang thai game."""

    print("\n========== GAME STATUS ==========")

    print("Turn:", state.turns)
    print("Score:", state.score)
    print("Pac-Man:", state.pacman)
    print("Ghosts:", state.ghosts)
    print("Food remaining:", len(state.foods))

    print("Power-up active:", state.powerup_active)
    print("Power-up timer:", state.powerup_timer)

    print("Status:", state.status)
    print("Message:", state.message)

    print("=================================")
