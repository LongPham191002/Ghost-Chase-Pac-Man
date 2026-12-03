
from itertools import product

from game.board import Board, get_neighbors
from game.engine import GameState, ACTIONS, step_turn
from ai.evaluation import evaluate_state


# =========================================================
# CAU HINH CHONG LAP
# =========================================================

LOOP_HISTORY_SIZE = 30
LOOP_PENALTY = 45.0


# =========================================================
# 1. SAO CHEP TRANG THAI GAME
# =========================================================

def copy_game_state(state):
    """Tao ban sao trang thai game de mo phong."""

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
# 2. CHONG LAP VI TRI
# =========================================================

def calculate_loop_penalty(position, recent_positions):
    """
    Phat khi Pac-Man quay lai vi tri da di qua.

    Vi tri xuat hien cang nhieu lan thi diem phat cang cao.
    """

    visit_count = recent_positions.count(position)

    return visit_count * LOOP_PENALTY


def update_position_history(
    recent_positions,
    new_position,
    max_history=LOOP_HISTORY_SIZE
):
    """Cap nhat lich su toi da 30 vi tri gan nhat."""

    updated_history = list(recent_positions)
    updated_history.append(new_position)

    return updated_history[-max_history:]


# =========================================================
# 3. CHUYEN VI TRI THANH HANH DONG
# =========================================================

def position_to_action(current, next_position):
    """Chuyen vi tri ke tiep thanh hanh dong."""

    for action, (dr, dc) in ACTIONS.items():

        if (
            current[0] + dr == next_position[0]
            and current[1] + dc == next_position[1]
        ):
            return action

    raise ValueError(
        f"Khong the chuyen vi tri {next_position} "
        f"thanh hanh dong tu {current}"
    )


# =========================================================
# 4. LAY HANH DONG HOP LE CUA PAC-MAN
# =========================================================

def get_pacman_actions(board, pacman):
    """Lay cac hanh dong hop le cua Pac-Man."""

    neighbors = get_neighbors(board, pacman)

    return [
        position_to_action(pacman, position)
        for position in neighbors
    ]


# =========================================================
# 5. LAY TO HOP HANH DONG CUA GHOST
# =========================================================

def get_ghost_action_combinations(board, ghosts):
    """
    Tao tat ca to hop hanh dong cua Ghost.

    Cac Ghost duoc gia dinh di chuyen doc lap,
    voi xac suat bang nhau cho moi huong hop le.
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


# =========================================================
# 6. HAM DANH GIA TRANG THAI
# =========================================================

def evaluate_pacman_state(board, state):
    """Danh gia trang thai tu goc nhin Pac-Man."""

    if state.status == "WON":
        return 10000.0

    if state.status == "LOST":
        return -10000.0

    return evaluate_state(
        board,
        state.pacman,
        state.ghosts,
        state.foods,
        state.powerup_pos,
        state.powerup_active,
    )


# =========================================================
# 7. CHANCE NODE - GHOST DI CHUYEN NGAU NHIEN
# =========================================================

def chance_ghost_value(
    board,
    state,
    pacman_action,
    depth,
    stats,
    recent_positions
):
    """
    Chance Node:

    Ghost di chuyen ngau nhien.
    Tinh gia tri ky vong cua cac ket qua co the xay ra.
    """

    stats["chance_nodes"] += 1

    combinations = get_ghost_action_combinations(
        board,
        state.ghosts
    )

    total_value = 0.0

    for ghost_actions in combinations:

        next_state = copy_game_state(state)

        # Thuc hien mot luot game.
        step_turn(
            board,
            next_state,
            pacman_action,
            ghost_actions
        )

        stats["outcomes"] += 1

        # Tinh muc phat neu Pac-Man quay lai vi tri cu.
        loop_penalty = calculate_loop_penalty(
            next_state.pacman,
            recent_positions
        )

        if loop_penalty > 0:
            stats["loop_penalties"] += 1

        # Cap nhat lich su rieng cho nhanh mo phong nay.
        next_history = update_position_history(
            recent_positions,
            next_state.pacman
        )

        if next_state.status != "PLAYING" or depth <= 1:

            value = evaluate_pacman_state(
                board,
                next_state
            )

            stats["leaves"] += 1

        else:

            value = max_pacman_value(
                board,
                next_state,
                depth - 1,
                stats,
                next_history
            )

        # Tru diem phat vong lap.
        value -= loop_penalty

        total_value += value

    # Gia tri ky vong cua Chance Node.
    return total_value / len(combinations)


# =========================================================
# 8. DECISION NODE - PAC-MAN CHON HANH DONG
# =========================================================

def max_pacman_value(
    board,
    state,
    depth,
    stats,
    recent_positions
):
    """
    Decision Node:

    Pac-Man chon hanh dong co gia tri ky vong cao nhat.
    """

    stats["decision_nodes"] += 1

    if state.status != "PLAYING" or depth <= 0:

        stats["leaves"] += 1

        return evaluate_pacman_state(
            board,
            state
        )

    best_value = float("-inf")

    pacman_actions = get_pacman_actions(
        board,
        state.pacman
    )

    if not pacman_actions:
        return evaluate_pacman_state(board, state)

    for pacman_action in pacman_actions:

        value = chance_ghost_value(
            board,
            state,
            pacman_action,
            depth,
            stats,
            recent_positions
        )

        best_value = max(best_value, value)

    return best_value


# =========================================================
# 9. EXPECTIMAX - CHON HANH DONG CHO PAC-MAN
# =========================================================

def choose_expectimax_action(
    board: Board,
    state: GameState,
    depth: int = 2,
    stats=None,
    recent_positions=None
):
    """
    Expectimax:

    Pac-Man: Decision Node (MAX).
    Ghost: Chance Node (EXPECTED VALUE).

    Lich su vi tri duoc su dung de han che di vong lap.
    """

    if depth < 1:
        raise ValueError(
            "depth phai lon hon hoac bang 1"
        )

    if state.status != "PLAYING":
        return "UP"

    if stats is None:
        stats = {}

    if recent_positions is None:
        recent_positions = []

    recent_positions = list(recent_positions)

    # Khoi tao thong ke.
    stats.clear()

    stats.update({
        "decision_nodes": 0,
        "chance_nodes": 0,
        "outcomes": 0,
        "leaves": 0,
        "loop_penalties": 0,
    })

    pacman_actions = get_pacman_actions(
        board,
        state.pacman
    )

    if not pacman_actions:
        return "UP"

    best_action = pacman_actions[0]
    best_value = float("-inf")

    # Thu tung hanh dong cua Pac-Man.
    for pacman_action in pacman_actions:

        value = chance_ghost_value(
            board,
            state,
            pacman_action,
            depth,
            stats,
            recent_positions
        )

        if value > best_value:
            best_value = value
            best_action = pacman_action

    return best_action
