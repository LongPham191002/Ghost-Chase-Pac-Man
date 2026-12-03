
from itertools import product

from game.board import Board, get_neighbors
from game.engine import GameState, ACTIONS, step_turn
from ai.evaluation import evaluate_state


# =========================================================
# 1. SAO CHEP TRANG THAI GAME
# =========================================================

def copy_game_state(state):
    """Tao ban sao GameState de mo phong."""

    return GameState(
        pacman=state.pacman,
        ghosts=tuple(state.ghosts),
        foods=set(state.foods),
        powerup_pos=state.powerup_pos,
        powerup_active=state.powerup_active,
        powerup_timer=state.powerup_timer,
        score=state.score,
        turns=state.turns,
        status=state.status,
        message=state.message,
    )


# =========================================================
# 2. CHUYEN VI TRI THANH HANH DONG
# =========================================================

def position_to_action(current, next_position):
    """Chuyen vi tri tiep theo thanh ten hanh dong."""

    for action, (dr, dc) in ACTIONS.items():

        if (
            current[0] + dr == next_position[0]
            and current[1] + dc == next_position[1]
        ):
            return action

    return "UP"


# =========================================================
# 3. TAO CAC TO HOP HANH DONG CUA GHOST
# =========================================================

def get_ghost_action_combinations(board, ghosts):
    """Tao tat ca cac to hop hanh dong hop le cua Ghost."""

    choices = []

    for ghost in ghosts:

        neighbors = get_neighbors(board, ghost)

        if not neighbors:
            choices.append(["UP"])
            continue

        actions = [
            position_to_action(ghost, position)
            for position in neighbors
        ]

        choices.append(actions)

    if not choices:
        return [tuple()]

    return list(product(*choices))


# =========================================================
# 4. HAM DANH GIA TU GOC NHIN GHOST
# =========================================================

def evaluate_ghost_state(board, state):
    """
    Diem cao: co loi cho Ghost.
    Diem thap: co loi cho Pac-Man.
    """

    if state.status == "LOST":
        return 10000.0

    if state.status == "WON":
        return -10000.0

    return -evaluate_state(
        board,
        state.pacman,
        state.ghosts,
        state.foods,
        state.powerup_pos,
        state.powerup_active,
    )


# =========================================================
# 5. NUT MAX - GHOST
# =========================================================

def max_ghost_value(
    board,
    state,
    pacman_action,
    depth,
    stats=None,
):
    """Ghost la MAX, chon hanh dong co loi nhat."""

    if stats is not None:
        stats["nodes"] += 1

    best_value = float("-inf")

    combinations = get_ghost_action_combinations(
        board,
        state.ghosts
    )

    for ghost_actions in combinations:

        next_state = copy_game_state(state)

        step_turn(
            board,
            next_state,
            pacman_action,
            ghost_actions,
        )

        if next_state.status != "PLAYING" or depth <= 1:

            value = evaluate_ghost_state(
                board,
                next_state
            )

            if stats is not None:
                stats["leaves"] += 1

        else:

            value = min_pacman_value(
                board,
                next_state,
                depth - 1,
                stats,
            )

        best_value = max(best_value, value)

    return best_value


# =========================================================
# 6. NUT MIN - PAC-MAN
# =========================================================

def min_pacman_value(
    board,
    state,
    depth,
    stats=None,
):
    """Pac-Man la MIN, chon nuoc di bat loi cho Ghost."""

    if stats is not None:
        stats["nodes"] += 1

    if state.status != "PLAYING" or depth <= 0:

        if stats is not None:
            stats["leaves"] += 1

        return evaluate_ghost_state(
            board,
            state
        )

    best_value = float("inf")

    # Xet cac hanh dong cua Pac-Man.
    pacman_actions = list(ACTIONS.keys())

    for pacman_action in pacman_actions:

        value = max_ghost_value(
            board,
            state,
            pacman_action,
            depth,
            stats,
        )

        best_value = min(best_value, value)

    return best_value


# =========================================================
# 7. HAM CHON HANH DONG MINIMAX
# =========================================================

def choose_minimax_actions(
    board: Board,
    state: GameState,
    pacman_action: str,
    depth: int = 3,
    stats=None,
):
    """
    Chon hanh dong cho Ghost bang Minimax.

    Ghost: MAX
    Pac-Man: MIN

    stats:
        nodes: Tong so nut tim kiem.
        leaves: So nut la.
        pruned: Luon bang 0 vi Minimax khong cat tia.
    """

    if depth < 1:
        raise ValueError(
            "depth phai lon hon hoac bang 1"
        )

    if stats is None:
        stats = {}

    stats.clear()

    stats.update({
        "nodes": 1,
        "leaves": 0,
        "pruned": 0,
    })

    if state.status != "PLAYING":

        stats["leaves"] += 1

        return tuple(
            "UP" for _ in state.ghosts
        )

    if pacman_action not in ACTIONS:
        raise ValueError(
            "Pac-Man action khong hop le"
        )

    best_value = float("-inf")

    best_actions = tuple(
        "UP" for _ in state.ghosts
    )

    combinations = get_ghost_action_combinations(
        board,
        state.ghosts
    )

    # Nut MAX goc: Ghost chon hanh dong.
    for ghost_actions in combinations:

        next_state = copy_game_state(state)

        step_turn(
            board,
            next_state,
            pacman_action,
            ghost_actions,
        )

        if next_state.status != "PLAYING" or depth <= 1:

            value = evaluate_ghost_state(
                board,
                next_state
            )

            stats["leaves"] += 1

        else:

            value = min_pacman_value(
                board,
                next_state,
                depth - 1,
                stats,
            )

        if value > best_value:

            best_value = value
            best_actions = ghost_actions

    return best_actions
