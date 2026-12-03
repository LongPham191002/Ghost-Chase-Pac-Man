
import pygame
import math


# Kich thuoc cua so
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 760

# Kich thuoc moi o tren ban do
CELL_SIZE = 60

# Vi tri ban do tren cua so
BOARD_X = 100
BOARD_Y = 130

# Mau sac
BACKGROUND = (10, 15, 30)
WALL_COLOR = (25, 80, 180)
WALL_BORDER = (60, 160, 255)
PACMAN_COLOR = (255, 220, 0)
GHOST_COLOR = (255, 65, 85)
FOOD_COLOR = (240, 240, 255)
POWERUP_COLOR = (0, 255, 200)
TEXT_COLOR = (240, 245, 255)
GRID_COLOR = (20, 30, 50)


class GameRenderer:

    def __init__(self):

        pygame.init()

        self.screen = pygame.display.set_mode(
            (WINDOW_WIDTH, WINDOW_HEIGHT)
        )

        pygame.display.set_caption(
            "GHOST CHASE - Pac-Man AI"
        )

        self.clock = pygame.time.Clock()

        self.title_font = pygame.font.SysFont(
            "Arial", 32, bold=True
        )

        self.font = pygame.font.SysFont(
            "Arial", 20
        )

        self.small_font = pygame.font.SysFont(
            "Arial", 15
        )

    def draw_text(self, text, x, y, font=None, color=TEXT_COLOR):

        if font is None:
            font = self.font

        image = font.render(
            str(text),
            True,
            color
        )

        self.screen.blit(image, (x, y))

    def cell_center(self, position):

        row, col = position

        x = BOARD_X + col * CELL_SIZE + CELL_SIZE // 2
        y = BOARD_Y + row * CELL_SIZE + CELL_SIZE // 2

        return x, y

    def draw_board(self, board, state):

        for row in range(board.rows):

            for col in range(board.cols):

                position = (row, col)

                rect = pygame.Rect(
                    BOARD_X + col * CELL_SIZE,
                    BOARD_Y + row * CELL_SIZE,
                    CELL_SIZE,
                    CELL_SIZE
                )

                # Nen o
                pygame.draw.rect(
                    self.screen,
                    BACKGROUND,
                    rect
                )

                # Tuong
                if position in board.walls:

                    pygame.draw.rect(
                        self.screen,
                        WALL_COLOR,
                        rect.inflate(-4, -4),
                        border_radius=8
                    )

                    pygame.draw.rect(
                        self.screen,
                        WALL_BORDER,
                        rect.inflate(-4, -4),
                        width=2,
                        border_radius=8
                    )

                else:

                    pygame.draw.rect(
                        self.screen,
                        GRID_COLOR,
                        rect,
                        width=1
                    )

        # Ve thuc an
        for food in state.foods:

            x, y = self.cell_center(food)

            pygame.draw.circle(
                self.screen,
                FOOD_COLOR,
                (x, y),
                5
            )

        # Ve Power-up
        if state.powerup_pos is not None:

            x, y = self.cell_center(state.powerup_pos)

            pygame.draw.circle(
                self.screen,
                POWERUP_COLOR,
                (x, y),
                12
            )

            pygame.draw.circle(
                self.screen,
                (255, 255, 255),
                (x, y),
                5
            )

        # Ve Ghost
        for ghost in state.ghosts:

            x, y = self.cell_center(ghost)

            ghost_color = GHOST_COLOR

            if state.powerup_active:
                ghost_color = (70, 130, 255)

            pygame.draw.circle(
                self.screen,
                ghost_color,
                (x, y),
                20
            )

            # Mat Ghost
            pygame.draw.circle(
                self.screen,
                (255, 255, 255),
                (x - 7, y - 5),
                6
            )

            pygame.draw.circle(
                self.screen,
                (255, 255, 255),
                (x + 7, y - 5),
                6
            )

            pygame.draw.circle(
                self.screen,
                (20, 20, 40),
                (x - 7, y - 5),
                3
            )

            pygame.draw.circle(
                self.screen,
                (20, 20, 40),
                (x + 7, y - 5),
                3
            )

        # Ve Pac-Man
        x, y = self.cell_center(state.pacman)

        pygame.draw.circle(
            self.screen,
            PACMAN_COLOR,
            (x, y),
            21
        )

        # Tao mieng Pac-Man
        mouth_points = [
            (x, y),
            (x + 23, y - 13),
            (x + 23, y + 13)
        ]

        pygame.draw.polygon(
            self.screen,
            BACKGROUND,
            mouth_points
        )

    def draw_hud(self, state):

        self.draw_text(
            "GHOST CHASE",
            100,
            25,
            self.title_font,
            PACMAN_COLOR
        )

        self.draw_text(
            "Score: " + str(state.score),
            100,
            80
        )

        self.draw_text(
            "Turn: " + str(state.turns),
            280,
            80
        )

        self.draw_text(
            "Food: " + str(len(state.foods)),
            420,
            80
        )

        self.draw_text(
            "Status: " + state.status,
            560,
            80
        )

        if state.powerup_active:

            self.draw_text(
                "POWER-UP: " + str(state.powerup_timer),
                100,
                745,
                self.small_font,
                POWERUP_COLOR
            )

        else:

            self.draw_text(
                "Arrow keys / WASD to move",
                100,
                745,
                self.small_font
            )

        if state.status == "WON":

            self.draw_text(
                "YOU WIN!",
                500,
                745,
                self.font,
                (50, 255, 100)
            )

        elif state.status == "LOST":

            self.draw_text(
                "GAME OVER",
                500,
                745,
                self.font,
                GHOST_COLOR
            )

    def draw(self, board, state):

        self.screen.fill(BACKGROUND)

        self.draw_hud(state)
        self.draw_board(board, state)

        pygame.display.flip()

    def close(self):

        pygame.quit()
