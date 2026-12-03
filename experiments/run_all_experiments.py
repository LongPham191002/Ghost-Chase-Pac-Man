import csv
import os
import random
import statistics
import sys
import time

# Add project root to Python module search path.
PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from game.board import create_board, DEFAULT_MAP
from game.engine import create_game, step_turn

from ai.ghost_policy import choose_ghost_action
from ai.expectimax import (
    choose_expectimax_action,
    get_pacman_actions,
)
from ai.search_utils import LOOP_HISTORY_SIZE
from ai.minimax import (
    max_ghost_value as minimax_value,
    copy_game_state as minimax_copy,
)
from ai.alphabeta import (
    max_ghost_value as alphabeta_value,
    copy_game_state as alphabeta_copy,
)


# =====================================================
# CONFIGURATION
# =====================================================

NUM_EPISODES = int(sys.argv[1]) if len(sys.argv) > 1 else 30
MAX_TURNS = 500
SEARCH_DEPTH = 2

SEEDS = list(range(1000, 1000 + NUM_EPISODES))

ALGORITHMS = ["MINIMAX", "ALPHABETA", "EXPECTIMAX"]
GHOST_BEHAVIORS = ["CHASE", "RANDOM"]

RESULTS_FILE = os.path.join(
    os.path.dirname(__file__),
    "all_algorithms_results.csv"
)

SUMMARY_FILE = os.path.join(
    os.path.dirname(__file__),
    "all_algorithms_summary.csv"
)


# =====================================================
# PAC-MAN ACTION SELECTION
# =====================================================

def choose_minimax_action(board, state, stats, recent_positions):
    actions = get_pacman_actions(board, state.pacman)

    if not actions:
        return "UP"

    best_action = actions[0]
    best_value = float("inf")

    for action in actions:
        value = minimax_value(
            board,
            minimax_copy(state),
            action,
            SEARCH_DEPTH,
            stats,
            recent_positions
        )

        # Pac-Man minimizes the Ghost's value.
        if value < best_value:
            best_value = value
            best_action = action

    return best_action


def choose_alphabeta_action(board, state, stats, recent_positions):
    actions = get_pacman_actions(board, state.pacman)

    if not actions:
        return "UP"

    best_action = actions[0]
    best_value = float("inf")

    for action in actions:
        value = alphabeta_value(
            board,
            alphabeta_copy(state),
            action,
            SEARCH_DEPTH,
            float("-inf"),
            float("inf"),
            stats,
            recent_positions
        )

        if value < best_value:
            best_value = value
            best_action = action

    return best_action


# =====================================================
# RUN ONE EPISODE
# =====================================================

def run_episode(board, algorithm, ghost_behavior, seed):

    random.seed(seed)

    state = create_game(board)

    recent_positions = [state.pacman]

    decision_times = []
    decision_nodes = []
    decision_pruned = []

    while state.status == "PLAYING" and state.turns < MAX_TURNS:

        stats = {
            "nodes": 0,
            "leaves": 0,
            "pruned": 0,
        }

        start_time = time.perf_counter()

        if algorithm == "MINIMAX":

            pacman_action = choose_minimax_action(
                board, state, stats, recent_positions
            )
            nodes = stats["nodes"]
            pruned = stats["pruned"]

        elif algorithm == "ALPHABETA":

            pacman_action = choose_alphabeta_action(
                board, state, stats, recent_positions
            )
            nodes = stats["nodes"]
            pruned = stats["pruned"]

        elif algorithm == "EXPECTIMAX":

            pacman_action = choose_expectimax_action(
                board,
                state,
                depth=SEARCH_DEPTH,
                stats=stats,
                recent_positions=recent_positions
            )
            nodes = stats["decision_nodes"]
            pruned = 0

        else:
            raise ValueError(
                f"Unknown algorithm: {algorithm}"
            )

        elapsed = time.perf_counter() - start_time

        decision_times.append(elapsed)
        decision_nodes.append(nodes)
        decision_pruned.append(pruned)

        # Ghosts follow the actual behavior being tested.
        ghost_actions = tuple(
            choose_ghost_action(
                board,
                ghost,
                state.pacman,
                behavior=ghost_behavior
            )
            for ghost in state.ghosts
        )

        old_pacman_position = state.pacman

        step_turn(
            board,
            state,
            pacman_action,
            ghost_actions
        )

        # Keep a shared history window for all algorithms.
        if state.pacman != old_pacman_position:
            recent_positions.append(state.pacman)
            recent_positions = recent_positions[-LOOP_HISTORY_SIZE:]

    if state.status == "WON":
        outcome = "WIN"
    elif state.status == "LOST":
        outcome = "LOSE"
    else:
        outcome = "TIMEOUT"

    return {
        "algorithm": algorithm,
        "ghost_behavior": ghost_behavior,
        "seed": seed,
        "outcome": outcome,
        "score": state.score,
        "turns": state.turns,
        "foods_remaining": len(state.foods),
        "average_decision_time": (
            statistics.mean(decision_times)
            if decision_times else 0
        ),
        "average_decision_nodes": (
            statistics.mean(decision_nodes)
            if decision_nodes else 0
        ),
        "average_pruned": (
            statistics.mean(decision_pruned)
            if decision_pruned else 0
        ),
        "decisions": len(decision_times),
    }


# =====================================================
# SAVE DETAILED RESULTS
# =====================================================

def save_results(results):

    fields = [
        "algorithm",
        "ghost_behavior",
        "seed",
        "outcome",
        "score",
        "turns",
        "foods_remaining",
        "average_decision_time",
        "average_decision_nodes",
        "average_pruned",
        "decisions",
    ]

    with open(
        RESULTS_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fields
        )

        writer.writeheader()
        writer.writerows(results)


# =====================================================
# CREATE SUMMARY
# =====================================================

def create_summary(results):

    summary = []

    for algorithm in ALGORITHMS:
        for behavior in GHOST_BEHAVIORS:

            group = [
                row for row in results
                if row["algorithm"] == algorithm
                and row["ghost_behavior"] == behavior
            ]

            if not group:
                continue

            wins = sum(
                row["outcome"] == "WIN"
                for row in group
            )

            losses = sum(
                row["outcome"] == "LOSE"
                for row in group
            )

            timeouts = sum(
                row["outcome"] == "TIMEOUT"
                for row in group
            )

            summary.append({
                "algorithm": algorithm,
                "ghost_behavior": behavior,
                "episodes": len(group),
                "wins": wins,
                "losses": losses,
                "timeouts": timeouts,
                "win_rate": wins / len(group) * 100,
                "average_score": statistics.mean(
                    row["score"] for row in group
                ),
                "average_turns": statistics.mean(
                    row["turns"] for row in group
                ),
                "average_decision_time": statistics.mean(
                    row["average_decision_time"]
                    for row in group
                ),
                "average_decision_nodes": statistics.mean(
                    row["average_decision_nodes"]
                    for row in group
                ),
                "average_pruned": statistics.mean(
                    row["average_pruned"]
                    for row in group
                ),
            })

    fields = list(summary[0].keys())

    with open(
        SUMMARY_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fields
        )

        writer.writeheader()
        writer.writerows(summary)

    return summary


# =====================================================
# MAIN EXPERIMENT
# =====================================================

def run_all_experiments():

    board = create_board(DEFAULT_MAP)

    results = []

    total = (
        len(ALGORITHMS)
        * len(GHOST_BEHAVIORS)
        * NUM_EPISODES
    )

    completed = 0

    print("\n========== GHOST CHASE EXPERIMENT ==========")
    print("Episodes per configuration:", NUM_EPISODES)
    print("Search depth:", SEARCH_DEPTH)
    print("Max turns:", MAX_TURNS)
    print("Seeds:", SEEDS[0], "to", SEEDS[-1])
    print("Total episodes:", total)

    for algorithm in ALGORITHMS:
        for behavior in GHOST_BEHAVIORS:

            print(
                f"\n--- {algorithm} vs {behavior} ---"
            )

            for seed in SEEDS:

                result = run_episode(
                    board,
                    algorithm,
                    behavior,
                    seed
                )

                results.append(result)
                completed += 1

                print(
                    f"[{completed}/{total}] "
                    f"{algorithm:10s} "
                    f"{behavior:6s} "
                    f"seed={seed} "
                    f"outcome={result['outcome']:7s} "
                    f"score={result['score']:6.1f} "
                    f"turns={result['turns']:3d}"
                )

                # Preserve progress if the run is interrupted.
                save_results(results)

    summary = create_summary(results)

    print("\n========== EXPERIMENT SUMMARY ==========")

    for row in summary:
        print(
            f"\n{row['algorithm']} vs {row['ghost_behavior']}"
        )
        print("Episodes:", row["episodes"])
        print("Win rate:", f"{row['win_rate']:.2f}%")
        print("Average score:", f"{row['average_score']:.2f}")
        print("Average turns:", f"{row['average_turns']:.2f}")
        print(
            "Average decision time:",
            f"{row['average_decision_time']:.6f}s"
        )
        print(
            "Average decision nodes:",
            f"{row['average_decision_nodes']:.2f}"
        )

    print("\nResults saved:")
    print(RESULTS_FILE)
    print(SUMMARY_FILE)


if __name__ == "__main__":
    run_all_experiments()
