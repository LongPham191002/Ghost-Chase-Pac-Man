
import csv
import os
import random
import time
import statistics

from game.board import create_board
from game.engine import create_game, step_turn
from ai.ghost_policy import choose_ghost_action
from ai.expectimax import choose_expectimax_action


# =====================================================
# CAU HINH THUC NGHIEM
# =====================================================

NUM_EPISODES = 30
MAX_TURNS = 500
EXPECTIMAX_DEPTH = 2

GHOST_BEHAVIORS = ["CHASE", "RANDOM"]

RESULT_DIR = "experiments"
DETAIL_FILE = os.path.join(
    RESULT_DIR,
    "expectimax_results.csv"
)

SUMMARY_FILE = os.path.join(
    RESULT_DIR,
    "expectimax_summary.csv"
)


# =====================================================
# CHAY MOT VAN GAME
# =====================================================

def run_episode(board, behavior, seed):
    """
    Chay mot van game.

    Pac-Man: Expectimax.
    Ghost: CHASE hoac RANDOM.
    """

    random.seed(seed)

    state = create_game(board)

    recent_positions = [state.pacman]

    decision_times = []
    decision_nodes = []

    while state.status == "PLAYING" and state.turns < MAX_TURNS:

        # ---------------------------------------------
        # 1. Expectimax chon hanh dong cho Pac-Man
        # ---------------------------------------------

        stats = {}

        start_time = time.perf_counter()

        pacman_action = choose_expectimax_action(
            board,
            state,
            depth=EXPECTIMAX_DEPTH,
            stats=stats,
            recent_positions=recent_positions
        )

        elapsed = time.perf_counter() - start_time

        decision_times.append(elapsed)

        decision_nodes.append(
            stats.get("decision_nodes", 0)
        )

        # ---------------------------------------------
        # 2. Ghost chon hanh dong
        # ---------------------------------------------

        ghost_actions = tuple(
            choose_ghost_action(
                board,
                ghost,
                state.pacman,
                behavior=behavior
            )
            for ghost in state.ghosts
        )

        # ---------------------------------------------
        # 3. Thuc hien mot luot game
        # ---------------------------------------------

        old_position = state.pacman

        step_turn(
            board,
            state,
            pacman_action,
            ghost_actions
        )

        # Cap nhat lich su vi tri Pac-Man
        if state.pacman != old_position:
            recent_positions.append(state.pacman)

        recent_positions = recent_positions[-6:]

    # ---------------------------------------------
    # 4. Tong hop ket qua mot van
    # ---------------------------------------------

    if state.status == "WON":
        outcome = "WIN"

    elif state.status == "LOST":
        outcome = "LOSE"

    else:
        outcome = "TIMEOUT"

    average_time = (
        statistics.mean(decision_times)
        if decision_times else 0
    )

    average_nodes = (
        statistics.mean(decision_nodes)
        if decision_nodes else 0
    )

    return {
        "behavior": behavior,
        "seed": seed,
        "outcome": outcome,
        "score": state.score,
        "turns": state.turns,
        "foods_remaining": len(state.foods),
        "average_decision_time": average_time,
        "average_decision_nodes": average_nodes,
        "decisions": len(decision_times)
    }


# =====================================================
# CHAY NHIEU VAN THUC NGHIEM
# =====================================================

def run_experiments():

    os.makedirs(RESULT_DIR, exist_ok=True)

    board = create_board()

    all_results = []

    print("\n======================================")
    print("       EXPECTIMAX EXPERIMENTS")
    print("======================================")

    print("Episodes per behavior:", NUM_EPISODES)
    print("Expectimax depth:", EXPECTIMAX_DEPTH)
    print("Maximum turns:", MAX_TURNS)

    # Chay tung loai Ghost
    for behavior in GHOST_BEHAVIORS:

        print("\n--------------------------------------")
        print("GHOST BEHAVIOR:", behavior)
        print("--------------------------------------")

        for episode in range(NUM_EPISODES):

            seed = 1000 + episode

            result = run_episode(
                board,
                behavior,
                seed
            )

            all_results.append(result)

            print(
                f"Episode {episode + 1:02d}/{NUM_EPISODES} | "
                f"Result: {result['outcome']:7} | "
                f"Score: {result['score']:4} | "
                f"Turns: {result['turns']:3} | "
                f"Time: {result['average_decision_time']:.6f}s"
            )

    # ---------------------------------------------
    # LUU KET QUA CHI TIET
    # ---------------------------------------------

    fieldnames = [
        "behavior",
        "seed",
        "outcome",
        "score",
        "turns",
        "foods_remaining",
        "average_decision_time",
        "average_decision_nodes",
        "decisions"
    ]

    with open(
        DETAIL_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(all_results)

    # ---------------------------------------------
    # TINH TOAN THONG KE
    # ---------------------------------------------

    summaries = []

    for behavior in GHOST_BEHAVIORS:

        results = [
            result
            for result in all_results
            if result["behavior"] == behavior
        ]

        wins = sum(
            result["outcome"] == "WIN"
            for result in results
        )

        losses = sum(
            result["outcome"] == "LOSE"
            for result in results
        )

        timeouts = sum(
            result["outcome"] == "TIMEOUT"
            for result in results
        )

        win_rate = wins / len(results) * 100

        average_score = statistics.mean(
            result["score"]
            for result in results
        )

        average_turns = statistics.mean(
            result["turns"]
            for result in results
        )

        average_time = statistics.mean(
            result["average_decision_time"]
            for result in results
        )

        average_nodes = statistics.mean(
            result["average_decision_nodes"]
            for result in results
        )

        summary = {
            "behavior": behavior,
            "episodes": len(results),
            "wins": wins,
            "losses": losses,
            "timeouts": timeouts,
            "win_rate_percent": win_rate,
            "average_score": average_score,
            "average_turns": average_turns,
            "average_decision_time": average_time,
            "average_decision_nodes": average_nodes
        }

        summaries.append(summary)

    # ---------------------------------------------
    # LUU BANG TONG KET
    # ---------------------------------------------

    with open(
        SUMMARY_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(summaries[0].keys())
        )

        writer.writeheader()
        writer.writerows(summaries)

    # ---------------------------------------------
    # IN KET QUA
    # ---------------------------------------------

    print("\n\n======================================")
    print("          EXPERIMENT SUMMARY")
    print("======================================")

    for summary in summaries:

        print("\nGhost:", summary["behavior"])

        print(
            f"Wins: {summary['wins']}/{summary['episodes']}"
        )

        print(
            f"Losses: {summary['losses']}"
        )

        print(
            f"Timeouts: {summary['timeouts']}"
        )

        print(
            f"Win rate: {summary['win_rate_percent']:.2f}%"
        )

        print(
            f"Average score: {summary['average_score']:.2f}"
        )

        print(
            f"Average turns: {summary['average_turns']:.2f}"
        )

        print(
            f"Average decision time: "
            f"{summary['average_decision_time']:.6f}s"
        )

        print(
            f"Average decision nodes: "
            f"{summary['average_decision_nodes']:.2f}"
        )

    print("\n======================================")
    print("Experiment completed!")
    print("Detailed results:", DETAIL_FILE)
    print("Summary results:", SUMMARY_FILE)
    print("======================================")


# =====================================================
# MAIN
# =====================================================

if __name__ == "__main__":
    run_experiments()
