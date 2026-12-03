
import random
from collections import deque

from game.board import get_neighbors


# Cac hanh dong di chuyen
DIRECTION_ACTIONS = {
    (-1, 0): "UP",
    (1, 0): "DOWN",
    (0, -1): "LEFT",
    (0, 1): "RIGHT",
}


def position_to_action(current, next_position):
    """Chuyen hai toa do thanh hanh dong."""

    dr = next_position[0] - current[0]
    dc = next_position[1] - current[1]

    return DIRECTION_ACTIONS.get((dr, dc), "UP")


def shortest_distance(board, start, goal):
    """
    BFS: tim khoang cach ngan nhat
    giua hai vi tri trong me cung.
    """

    if start == goal:
        return 0

    queue = deque([(start, 0)])
    visited = {start}

    while queue:

        current, distance = queue.popleft()

        for neighbor in get_neighbors(board, current):

            if neighbor in visited:
                continue

            if neighbor == goal:
                return distance + 1

            visited.add(neighbor)
            queue.append((neighbor, distance + 1))

    # Khong tim thay duong di
    return float("inf")


def choose_chase_action(board, ghost, pacman):
    """
    Ghost chon nuoc di co khoang cach
    ngan nhat den Pac-Man.
    """

    neighbors = get_neighbors(board, ghost)

    if not neighbors:
        return "UP"

    best_position = None
    best_distance = float("inf")

    for neighbor in neighbors:

        distance = shortest_distance(
            board,
            neighbor,
            pacman
        )

        if distance < best_distance:
            best_distance = distance
            best_position = neighbor

    if best_position is None:
        return "UP"

    return position_to_action(
        ghost,
        best_position
    )


def choose_random_action(board, ghost):
    """
    Ghost chon ngau nhien mot nuoc di hop le.
    """

    neighbors = get_neighbors(board, ghost)

    if not neighbors:
        return "UP"

    next_position = random.choice(neighbors)

    return position_to_action(
        ghost,
        next_position
    )


def choose_ghost_action(
    board,
    ghost,
    pacman,
    behavior="CHASE"
):
    """
    Lua chon chinh sach di chuyen cua Ghost.

    CHASE: duoi theo Pac-Man
    RANDOM: di chuyen ngau nhien
    """

    if behavior == "CHASE":

        return choose_chase_action(
            board,
            ghost,
            pacman
        )

    elif behavior == "RANDOM":

        return choose_random_action(
            board,
            ghost
        )

    else:

        raise ValueError(
            "Behavior phai la CHASE hoac RANDOM"
        )
