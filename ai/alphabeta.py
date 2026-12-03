from itertools import product

from game.board import Board, get_neighbors
from game.engine import GameState, ACTIONS, step_turn
from ai.evaluation import evaluate_state
from ai.search_utils import (
    calculate_loop_penalty,
    update_position_history,
)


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
# 3. CAC HANH DONG HOP LE CUA PAC-MAN
# =========================================================

def get_pacman_legal_actions(board, position):
    """Chi tra ve cac hanh dong khong di xuyen tuong."""

    neighbors = get_neighbors(board, position)

    return [
        position_to_action(position, next_position)
        for next_position in neighbors
    ]


# =========================================================
# 4. TAO CAC TO HOP HANH DONG CUA GHOST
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
# 5. HAM DANH GIA TU GOC NHIN GHOST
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
# 6. CAP NHAT LICH SU VA LOOP PENALTY
# =========================================================

def update_search_history(previous_state, next_state, recent_positions):
    """Cap nhat lich su di chuyen cua Pac-Man."""

    if next_state.pacman == previous_state.pacman:
        return recent_positions, 0.0

    penalty = calculate_loop_penalty(
        next_state.pacman,
        recent_positions,
    )

    updated_history = update_position_history(
        recent_positions,
        next_state.pacman,
    )

    return updated_history, penalty


# =========================================================
# 7. NUT MAX - GHOST
# =========================================================

def max_ghost_value(
    board,
    state,
    pacman_action,
    depth,
    alpha,
    beta,
    stats,
    recent_positions=None,
):
    """Ghost la MAX, su dung Alpha-Beta cat tia."""

    if recent_positions is None:
        recent_positions = [state.pacman]

    stats["nodes"] += 1

    best_value = float("-inf")

    combinations = get_ghost_action_combinations(
        board,
        state.ghosts,
    )

    for index, ghost_actions in enumerate(combinations):

        next_state = copy_game_state(state)

        step_turn(
            board,
            next_state,
            pacman_action,
            ghost_actions,
        )

        next_history, loop_penalty = update_search_history(
            state,
            next_state,
            recent_positions,
        )

        if next_state.status != "PLAYING":

            value = evaluate_ghost_state(
                board,
                next_state,
            )

            stats["leaves"] += 1

        elif depth <= 1:

            value = (
                evaluate_ghost_state(board, next_state)
                + loop_penalty
            )

            stats["leaves"] += 1

        else:

            value = min_pacman_value(
                board,
                next_state,
                depth - 1,
                alpha,
                beta,
                stats,
                next_history,
            ) + loop_penalty

        best_value = max(best_value, value)

        # Cap nhat alpha cua MAX
        alpha = max(alpha, best_value)

        # Cat tia
        if alpha >= beta:

            stats["pruned"] += (
                len(combinations) - index - 1
            )

            break

    return best_value


# =========================================================
# 8. NUT MIN - PAC-MAN
# =========================================================

def min_pacman_value(
    board,
    state,
    depth,
    alpha,
    beta,
    stats,
    recent_positions=None,
):
    """Pac-Man la MIN."""

    if recent_positions is None:
        recent_positions = [state.pacman]

    stats["nodes"] += 1

    if state.status != "PLAYING" or depth <= 0:

        stats["leaves"] += 1

        return evaluate_ghost_state(
            board,
            state,
        )

    best_value = float("inf")

    pacman_actions = get_pacman_legal_actions(
        board,
        state.pacman,
    )

    if not pacman_actions:
        stats["leaves"] += 1
        return evaluate_ghost_state(board, state)

    for index, pacman_action in enumerate(pacman_actions):

        value = max_ghost_value(
            board,
            state,
            pacman_action,
            depth,
            alpha,
            beta,
            stats,
            recent_positions,
        )

        best_value = min(best_value, value)

        # Cap nhat beta cua MIN
        beta = min(beta, best_value)

        # Cat tia
        if alpha >= beta:

            stats["pruned"] += (
                len(pacman_actions) - index - 1
            )

            break

    return best_value


# =========================================================
# 9. HAM CHON HANH DONG ALPHA-BETA
# =========================================================

def choose_alphabeta_actions(
    board: Board,
    state: GameState,
    pacman_action: str,
    depth: int = 3,
    stats=None,
    recent_positions=None,
):
    """
    Chon hanh dong cho Ghost bang Alpha-Beta.

    Ghost: MAX
    Pac-Man: MIN

    Tra ve:
        Tuple cac hanh dong cua Ghost.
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

    if recent_positions is None:
        recent_positions = [state.pacman]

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

    alpha = float("-inf")
    beta = float("inf")

    combinations = get_ghost_action_combinations(
        board,
        state.ghosts,
    )

    for index, ghost_actions in enumerate(combinations):

        next_state = copy_game_state(state)

        step_turn(
            board,
            next_state,
            pacman_action,
            ghost_actions,
        )

        next_history, loop_penalty = update_search_history(
            state,
            next_state,
            recent_positions,
        )

        if next_state.status != "PLAYING":

            value = evaluate_ghost_state(
                board,
                next_state,
            )

            stats["leaves"] += 1

        elif depth <= 1:

            value = (
                evaluate_ghost_state(board, next_state)
                + loop_penalty
            )

            stats["leaves"] += 1

        else:

            value = min_pacman_value(
                board,
                next_state,
                depth - 1,
                alpha,
                beta,
                stats,
                next_history,
            ) + loop_penalty

        if value > best_value:

            best_value = value
            best_actions = ghost_actions

        # Cap nhat alpha tai nut MAX goc
        alpha = max(alpha, best_value)

        # Cat cac nhanh khong can thiet
        if alpha >= beta:

            stats["pruned"] += (
                len(combinations) - index - 1
            )

            break

    return best_actions
