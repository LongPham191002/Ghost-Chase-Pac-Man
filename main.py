import time
from collections import deque

import pygame

from game.board import create_board
from game.engine import create_game, step_turn
from game.renderer import GameRenderer
from audio_manager import AudioManager
from ai.ghost_policy import choose_ghost_action
from ai.minimax import choose_minimax_actions
from ai.alphabeta import choose_alphabeta_actions
from ai.expectimax import choose_expectimax_action


KEY_ACTIONS = {
    pygame.K_UP: "UP",
    pygame.K_DOWN: "DOWN",
    pygame.K_LEFT: "LEFT",
    pygame.K_RIGHT: "RIGHT",
    pygame.K_w: "UP",
    pygame.K_s: "DOWN",
    pygame.K_a: "LEFT",
    pygame.K_d: "RIGHT",
}

AUTO_MOVE_INTERVAL = 0.25
SEARCH_DEPTH = 2
HISTORY_SIZE = 30


def main():
    pygame.init()
    renderer = GameRenderer()
    audio = AudioManager()

    screen = "MENU"
    selected_mode = "CHASE"
    board = None
    state = None
    recent_positions = deque(maxlen=HISTORY_SIZE)
    last_auto_move = 0.0

    def start_game(mode):
        nonlocal screen, selected_mode, board, state, recent_positions, last_auto_move
        selected_mode = mode
        board = create_board()
        state = create_game(board)
        recent_positions = deque([state.pacman], maxlen=HISTORY_SIZE)
        last_auto_move = 0.0
        screen = "GAME"
        audio.play("start")

    running = True
    while running:
        pacman_action = None

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if screen == "GAME":
                        screen = "MENU"
                    elif screen in ("RULES", "MODES"):
                        screen = "MENU"
                    else:
                        running = False
                    continue

                if screen == "GAME" and state is not None and state.status == "PLAYING":
                    if selected_mode != "EXPECTIMAX AUTO" and event.key in KEY_ACTIONS:
                        pacman_action = KEY_ACTIONS[event.key]

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                clicked = renderer.button_at(event.pos)
                if clicked is not None:
                    audio.play("click")

                if clicked == "play":
                    screen = "MODES"
                elif clicked == "rules":
                    screen = "RULES"
                elif clicked == "quit":
                    running = False
                elif clicked == "back":
                    screen = "MENU"
                elif clicked in ("CHASE", "RANDOM", "MINIMAX", "ALPHA-BETA", "EXPECTIMAX AUTO"):
                    start_game(clicked)
                elif clicked == "restart" and selected_mode:
                    start_game(selected_mode)
                elif clicked == "menu":
                    screen = "MENU"

        if not running:
            break

        # Chuyển nhạc nền theo màn hình; không can thiệp vào luật chơi/AI.
        audio.set_music("game" if screen == "GAME" else "menu")

        # Chỉ cập nhật trạng thái khi đang ở màn hình game và game chưa kết thúc.
        if screen == "GAME" and state is not None and state.status == "PLAYING":
            if selected_mode == "EXPECTIMAX AUTO":
                now = time.perf_counter()
                if now - last_auto_move >= AUTO_MOVE_INTERVAL:
                    pacman_action = choose_expectimax_action(
                        board,
                        state,
                        depth=SEARCH_DEPTH,
                        recent_positions=list(recent_positions),
                    )
                    last_auto_move = now

            if pacman_action is not None:
                if selected_mode == "MINIMAX":
                    ghost_actions = choose_minimax_actions(
                        board,
                        state,
                        pacman_action,
                        depth=SEARCH_DEPTH,
                        recent_positions=list(recent_positions),
                    )
                elif selected_mode == "ALPHA-BETA":
                    ghost_actions = choose_alphabeta_actions(
                        board,
                        state,
                        pacman_action,
                        depth=SEARCH_DEPTH,
                        recent_positions=list(recent_positions),
                    )
                else:
                    ghost_behavior = "RANDOM" if selected_mode == "EXPECTIMAX AUTO" else selected_mode
                    ghost_actions = tuple(
                        choose_ghost_action(board, ghost, state.pacman, ghost_behavior)
                        for ghost in state.ghosts
                    )

                old_position = state.pacman
                old_food_count = len(state.foods)
                old_powerup_pos = state.powerup_pos
                old_status = state.status

                step_turn(board, state, pacman_action, ghost_actions)

                # Âm thanh được kích hoạt dựa trên thay đổi trạng thái sau lượt đi.
                if len(state.foods) < old_food_count:
                    audio.play("eat")
                if old_powerup_pos is not None and state.powerup_pos is None:
                    audio.play("powerup")
                if old_status == "PLAYING" and state.status == "WON":
                    audio.play("victory")
                elif old_status == "PLAYING" and state.status == "LOST":
                    audio.play("game_over")

                if state.pacman != old_position:
                    recent_positions.append(state.pacman)

        if screen == "MENU":
            renderer.draw_main_menu()
        elif screen == "MODES":
            renderer.draw_mode_menu()
        elif screen == "RULES":
            renderer.draw_rules_menu()
        elif screen == "GAME":
            renderer.draw_game(board, state, selected_mode)

        renderer.clock.tick(60)

    audio.close()
    renderer.close()


if __name__ == "__main__":
    main()
