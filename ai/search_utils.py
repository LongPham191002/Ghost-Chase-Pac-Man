"""
Shared utilities for search algorithms.
"""

LOOP_HISTORY_SIZE = 30
LOOP_PENALTY = 45.0


def calculate_loop_penalty(position, recent_positions):
    """
    Penalize Pac-Man for revisiting recently visited positions.
    """
    visit_count = recent_positions.count(position)
    return visit_count * LOOP_PENALTY


def update_position_history(
    recent_positions,
    new_position,
    max_history=LOOP_HISTORY_SIZE
):
    """
    Return a new history list without modifying the original.
    """
    updated_history = list(recent_positions)
    updated_history.append(new_position)

    return updated_history[-max_history:]
