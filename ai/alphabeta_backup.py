
from itertools import product

from game.board import Board, get_neighbors
from game.engine import GameState, ACTIONS, step_turn
from ai.evaluation import evaluate_state


def copy_game_state(state):
    """
    Tao ban sao GameState de mo phong.
    Khong lam thay doi trang thai game that.
    """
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


def position_to_action(current, next_position):
    """Chuyen vi tri tiep theo thanh ten hanh dong."""
    for action, (dr, dc) in ACTIONS.items():
        if (
            current[0] + dr == next_position[0]
            and current[1] + dc == next_position[1]
        ):
            return action

    return "UP"


def get_ghost_action_combinations(board, ghosts):
    """
    Tao tat ca cac to hop hanh dong hop le
    cua mot hoac nhieu Ghost.
    """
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


def evaluate_ghost_state(board, state):
    """
    Danh gia trang thai tu goc nhin Ghost.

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


def max_ghost_value(
    board,
    state,
    pacman_action,
    depth,
    alpha,
    beta,
    stats,
):
    """
    Ghost la MAX.
    Alpha-Beta cat tia cac nhanh khong can thiet.
    """
    stats["nodes"] += 1

    best_value = float("-inf")

    combinations = get_ghost_action_combinations(
        board,
        state.ghosts
    )

    for index, ghost_actions in enumerate(combinations):

        next_state = copy_game_state(state)

        step_turn(
            board,
            next_state,
            pacman_action,
            ghost_actions,
        )

        if next_state.status != "PLAYING" or depth <= 1:
            value = evaluate_ghost_state(board, next_state)
            stats["leaves"] += 1

        else:
            value = min_pacman_value(
                board,
                next_state,
                depth - 1,
                alpha,
                beta,
                stats,
            )

        best_value = max(best_value, value)

        # Cap nhat alpha cua MAX
        alpha = max(alpha, best_value)

        # Cat tia
        if alpha >= beta:
            stats["pruned"] += len(combinations) - index - 1
            break

    return best_value


def min_pacman_value(
    board,
    state,
    depth,
    alpha,
    beta,
    stats,
):
    """
    Pac-Man la MIN.
    """
    stats["nodes"] += 1

    if state.status != "PLAYING" or depth <= 0:
        stats["leaves"] += 1
        return evaluate_ghost_state(board, state)

    best_value = float("inf")

    pacman_actions = list(ACTIONS.keys())

    for index, pacman_action in enumerate(pacman_actions):

        value = max_ghost_value(
            board,
            state,
            pacman_action,
            depth,
            alpha,
            beta,
            stats,
        )

        best_value = min(best_value, value)

        # Cap nhat beta cua MIN
        beta = min(beta, best_value)

        # Cat tia
        if alpha >= beta:
            stats["pruned"] += len(pacman_actions) - index - 1
            break

    return best_value


def choose_alphabeta_actions(
    board: Board,
    state: GameState,
    pacman_action: str,
    depth: int = 3,
    stats=None,
):
    """
    Chon hanh dong cho Ghost bang Alpha-Beta.

    Ghost: MAX
    Pac-Man: MIN

    Tra ve:
        Tuple cac hanh dong cua Ghost.

    stats (tuy chon):
        Dem so node, leaf va nhanh bi cat.
    """

    if depth < 1:
        raise ValueError("depth phai lon hon hoac bang 1")

    if state.status != "PLAYING":
        return tuple("UP" for _ in state.ghosts)

    if pacman_action not in ACTIONS:
        raise ValueError("Pac-Man action khong hop le")

    # Khoi tao thong ke tim kiem
    if stats is None:
        stats = {}

    stats.clear()
    stats.update({
        "nodes": 0,
        "leaves": 0,
        "pruned": 0,
    })

    stats["nodes"] += 1

    best_value = float("-inf")
    best_actions = tuple("UP" for _ in state.ghosts)

    alpha = float("-inf")
    beta = float("inf")

    combinations = get_ghost_action_combinations(
        board,
        state.ghosts
    )

    for index, ghost_actions in enumerate(combinations):

        next_state = copy_game_state(state)

        step_turn(
            board,
            next_state,
            pacman_action,
            ghost_actions,
        )

        if next_state.status != "PLAYING" or depth <= 1:
            value = evaluate_ghost_state(board, next_state)
            stats["leaves"] += 1

        else:
            value = min_pacman_value(
                board,
                next_state,
                depth - 1,
                alpha,
                beta,
                stats,
            )

        if value > best_value:
            best_value = value
            best_actions = ghost_actions

        # Cap nhat alpha tai nut MAX goc
        alpha = max(alpha, best_value)

        # Cat cac hanh dong Ghost con lai neu khong can thiet
        if alpha >= beta:
            stats["pruned"] += len(combinations) - index - 1
            break

    return best_actions
