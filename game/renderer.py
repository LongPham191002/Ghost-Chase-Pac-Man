import math
import pygame

# Ghost Chase - refined arcade renderer
# Presentation only: does not modify Board, GameState, engine rules or AI algorithms.

WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 850

CELL_SIZE = 56
BOARD_X = 220
BOARD_Y = 174

BG_TOP = (7, 12, 29)
BG_BOTTOM = (12, 24, 46)
PANEL = (15, 28, 52)
PANEL_ALT = (20, 38, 68)
PANEL_HOVER = (29, 54, 88)
BORDER = (48, 76, 116)
BLUE = (65, 166, 255)
CYAN = (65, 225, 222)
YELLOW = (255, 215, 64)
RED = (255, 91, 116)
GREEN = (73, 222, 151)
WHITE = (239, 245, 255)
MUTED = (153, 172, 201)
WALL = (19, 49, 94)
WALL_EDGE = (61, 137, 225)
FLOOR = (10, 21, 40)
FOOD = (222, 237, 255)
POWER = (63, 235, 202)


class GameRenderer:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("GHOST CHASE | Arcade AI")
        self.clock = pygame.time.Clock()
        self.title_font = pygame.font.SysFont("Arial", 43, bold=True)
        self.hero_font = pygame.font.SysFont("Arial", 54, bold=True)
        self.heading_font = pygame.font.SysFont("Arial", 25, bold=True)
        self.font = pygame.font.SysFont("Arial", 18)
        self.small_font = pygame.font.SysFont("Arial", 15)
        self.tiny_font = pygame.font.SysFont("Arial", 12)
        self.buttons = {}
        self._time = 0.0

    def _tick(self):
        self._time = pygame.time.get_ticks() / 1000.0

    def draw_text(self, text, x, y, font=None, color=WHITE, center=False):
        font = font or self.font
        surf = font.render(str(text), True, color)
        rect = surf.get_rect()
        rect.center = (int(x), int(y)) if center else rect.topleft
        if not center:
            rect.topleft = (int(x), int(y))
        self.screen.blit(surf, rect)
        return rect

    def _fit_text(self, text, font, max_width):
        text = str(text)
        if font.size(text)[0] <= max_width:
            return text
        while text and font.size(text + "...")[0] > max_width:
            text = text[:-1]
        return text.rstrip() + "..."

    def _panel(self, rect, color=PANEL, radius=16, border=BORDER, shadow=True):
        rect = pygame.Rect(rect)
        if shadow:
            sh = pygame.Surface((rect.w + 16, rect.h + 16), pygame.SRCALPHA)
            pygame.draw.rect(sh, (0, 0, 0, 75), (8, 8, rect.w, rect.h), border_radius=radius)
            self.screen.blit(sh, (rect.x - 8, rect.y - 4))
        pygame.draw.rect(self.screen, color, rect, border_radius=radius)
        if border:
            pygame.draw.rect(self.screen, border, rect, 1, border_radius=radius)
        return rect

    def _background(self):
        for y in range(WINDOW_HEIGHT):
            t = y / (WINDOW_HEIGHT - 1)
            c = tuple(int(BG_TOP[i] * (1 - t) + BG_BOTTOM[i] * t) for i in range(3))
            pygame.draw.line(self.screen, c, (0, y), (WINDOW_WIDTH, y))
        for x in range(20, WINDOW_WIDTH, 44):
            for y in range(18, WINDOW_HEIGHT, 44):
                p = int((math.sin(self._time * 1.3 + x * .018 + y * .018) + 1) * 1.2)
                pygame.draw.circle(self.screen, (22 + p, 39 + p, 65 + p), (x, y), 1)

    def _brand(self):
        self.draw_text("GHOST", 38, 25, self.heading_font, YELLOW)
        self.draw_text("CHASE", 128, 25, self.heading_font, WHITE)
        self.draw_text("ARCADE AI", 40, 56, self.tiny_font, MUTED)

    def draw_button(self, key, label, rect, fill=PANEL_ALT, text_color=WHITE,
                    font=None, accent=BLUE, enabled=True):
        rect = pygame.Rect(rect)
        self.buttons[key] = rect
        hover = enabled and rect.collidepoint(pygame.mouse.get_pos())
        color = PANEL_HOVER if hover else fill
        if not enabled:
            color = (29, 36, 51)
        pygame.draw.rect(self.screen, (4, 9, 20), rect.move(0, 3), border_radius=12)
        pygame.draw.rect(self.screen, color, rect, border_radius=12)
        pygame.draw.rect(self.screen, accent if hover else BORDER, rect, 2, border_radius=12)
        self.draw_text(label, rect.centerx, rect.centery, font or self.small_font,
                       text_color if enabled else MUTED, center=True)

    def button_at(self, position):
        for key, rect in reversed(list(self.buttons.items())):
            if rect.collidepoint(position):
                return key
        return None

    def _pacman(self, center, radius=20, mouth=.55, background=FLOOR):
        x, y = center
        pygame.draw.circle(self.screen, YELLOW, (x, y), radius)
        # Cut-out mouth matches the actual tile/background, so no dark square appears.
        a = max(.18, min(.85, mouth))
        points = [(x, y),
                  (x + int(radius * math.cos(a)), y - int(radius * math.sin(a))),
                  (x + radius + 2, y),
                  (x + int(radius * math.cos(a)), y + int(radius * math.sin(a)))]
        pygame.draw.polygon(self.screen, background, points)

    def _ghost(self, center, radius=19, color=RED):
        x, y = center
        top = y - radius
        # Rounded dome and clean scalloped lower edge.
        pygame.draw.circle(self.screen, color, (x, top + radius), radius)
        pygame.draw.rect(self.screen, color, (x - radius, top + radius - 2, radius * 2, radius))
        bottom = top + radius * 2
        pygame.draw.polygon(self.screen, color, [
            (x - radius, bottom - 3), (x - radius, bottom - 8),
            (x - radius // 2, bottom - 2), (x, bottom - 8),
            (x + radius // 2, bottom - 2), (x + radius, bottom - 8),
            (x + radius, bottom - 3)
        ])
        for dx in (-7, 7):
            pygame.draw.ellipse(self.screen, WHITE, (x + dx - 5, y - 5, 10, 13))
            pygame.draw.circle(self.screen, (20, 31, 52), (x + dx + 1, y), 3)

    # Main menu
    def draw_main_menu(self):
        self._tick()
        self.buttons = {}
        self._background()
        self._brand()
        self._panel((155, 112, 690, 625), color=(12, 24, 47), radius=25)
        self.draw_text("THE MAZE IS WAITING", 500, 174, self.small_font, CYAN, center=True)
        self.draw_text("GHOST CHASE", 500, 238, self.hero_font, YELLOW, center=True)
        self.draw_text("A MULTI-AGENT PAC-MAN EXPERIENCE", 500, 285, self.small_font, MUTED, center=True)
        cy = 375 + int(math.sin(self._time * 2) * 4)
        self._pacman((425, cy), 31, .48, (12, 24, 47))
        self._ghost((545, cy), 29, RED)
        self.draw_button("play", "PLAY GAME", (335, 465, 330, 60),
                         fill=(22, 77, 126), accent=CYAN, font=self.heading_font)
        self.draw_button("rules", "HOW TO PLAY", (335, 540, 330, 54),
                         accent=BLUE)
        self.draw_button("quit", "EXIT GAME", (335, 610, 330, 48),
                         fill=(62, 35, 54), accent=RED)
        self.draw_text("COLLECT  •  SURVIVE  •  OUTSMART", 500, 690, self.tiny_font, MUTED, center=True)
        pygame.display.flip()

    # Mode menu
    def draw_mode_menu(self):
        self._tick()
        self.buttons = {}
        self._background()
        self._brand()
        self.draw_text("SELECT YOUR MODE", 500, 91, self.title_font, WHITE, center=True)
        self.draw_text("Choose how Pac-Man and the Ghosts behave", 500, 129, self.small_font, MUTED, center=True)
        modes = [
            ("CHASE", "YOU CONTROL PAC-MAN", "Ghost follows the shortest path", RED),
            ("RANDOM", "YOU CONTROL PAC-MAN", "Ghost makes random legal moves", CYAN),
            ("MINIMAX", "YOU CONTROL PAC-MAN", "Adversarial search controls Ghost", (177, 126, 255)),
            ("ALPHA-BETA", "YOU CONTROL PAC-MAN", "Minimax with Alpha-Beta pruning", BLUE),
            ("EXPECTIMAX AUTO", "AI CONTROLS PAC-MAN", "Expectimax vs random Ghost", YELLOW),
        ]
        x, w, h, y = 145, 710, 88, 174
        for mode, role, desc, accent in modes:
            self._panel((x, y, w, h), color=(14, 27, 51), radius=14, shadow=False)
            pygame.draw.rect(self.screen, accent, (x, y + 13, 5, h - 26), border_radius=2)
            self.draw_text(mode, x + 22, y + 12, self.heading_font, accent)
            self.draw_text(role, x + 23, y + 48, self.tiny_font, WHITE)
            self.draw_text(self._fit_text(desc, self.small_font, 270),
                           x + 285, y + 34, self.small_font, MUTED)
            self.draw_button(mode, "SELECT  ›", (x + 565, y + 21, 122, 46),
                             fill=(23, 45, 76), accent=accent)
            y += 99
        self.draw_button("back", "‹  BACK TO MENU", (390, 690, 220, 48),
                         fill=(49, 42, 66), accent=RED)
        pygame.display.flip()

    # Rules
    def draw_rules_menu(self):
        self._tick()
        self.buttons = {}
        self._background()
        self._brand()
        self.draw_text("HOW TO PLAY", 500, 80, self.title_font, WHITE, center=True)
        self.draw_text("The essentials before entering the maze", 500, 119, self.small_font, MUTED, center=True)
        cards = [
            ((75, 160, 405, 205), "01  OBJECTIVE", CYAN, [
                "Collect all food dots to win.",
                "Avoid colliding with the Ghosts.",
                "Power-ups protect Pac-Man temporarily."
            ]),
            ((520, 160, 405, 205), "02  CONTROLS", BLUE, [
                "Arrow keys or W / A / S / D",
                "Move one tile per turn.",
                "ESC returns to the main menu."
            ]),
            ((75, 390, 405, 205), "03  SCORING", YELLOW, [
                "Each food dot gives +10 points.",
                "Score and turn count appear",
                "above the maze during play."
            ]),
            ((520, 390, 405, 205), "04  AI MODES", (177, 126, 255), [
                "CHASE / RANDOM: Ghost policies.",
                "MINIMAX / ALPHA-BETA: adversarial AI.",
                "EXPECTIMAX AUTO: AI moves Pac-Man."
            ]),
        ]
        for rect, title, accent, lines in cards:
            self._panel(rect, color=(14, 27, 51), radius=16, shadow=False)
            self.draw_text(title, rect[0] + 20, rect[1] + 18, self.heading_font, accent)
            yy = rect[1] + 67
            for line in lines:
                pygame.draw.circle(self.screen, accent, (rect[0] + 24, yy + 7), 3)
                self.draw_text(self._fit_text(line, self.small_font, rect[2] - 65),
                               rect[0] + 38, yy, self.small_font, WHITE)
                yy += 34
        self.draw_button("back", "‹  BACK TO MENU", (390, 650, 220, 50),
                         fill=(49, 42, 66), accent=RED)
        pygame.display.flip()

    # Board
    def cell_center(self, position):
        row, col = position
        return (BOARD_X + col * CELL_SIZE + CELL_SIZE // 2,
                BOARD_Y + row * CELL_SIZE + CELL_SIZE // 2)

    def draw_board(self, board, state):
        maze = pygame.Rect(BOARD_X - 10, BOARD_Y - 10,
                           board.cols * CELL_SIZE + 20, board.rows * CELL_SIZE + 20)
        self._panel(maze, color=(6, 14, 29), radius=16, border=(43, 76, 121))
        for row in range(board.rows):
            for col in range(board.cols):
                pos = (row, col)
                rect = pygame.Rect(BOARD_X + col * CELL_SIZE,
                                   BOARD_Y + row * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                if pos in board.walls:
                    inner = rect.inflate(-5, -5)
                    pygame.draw.rect(self.screen, (13, 34, 68), inner, border_radius=8)
                    pygame.draw.rect(self.screen, WALL, inner.inflate(-4, -4), border_radius=6)
                    pygame.draw.rect(self.screen, WALL_EDGE, inner.inflate(-4, -4), 1, border_radius=6)
                    pygame.draw.line(self.screen, (73, 145, 228),
                                     (inner.x + 9, inner.y + 7), (inner.right - 9, inner.y + 7), 2)
                else:
                    pygame.draw.rect(self.screen, FLOOR, rect)
                    pygame.draw.rect(self.screen, (22, 39, 62), rect, 1)
        for food in state.foods:
            x, y = self.cell_center(food)
            pygame.draw.circle(self.screen, (80, 126, 166), (x, y), 4)
            pygame.draw.circle(self.screen, FOOD, (x, y), 2)
        if state.powerup_pos is not None:
            x, y = self.cell_center(state.powerup_pos)
            r = 11 + int(2 * math.sin(self._time * 5))
            pygame.draw.circle(self.screen, (25, 100, 93), (x, y), r + 5, 2)
            pygame.draw.circle(self.screen, POWER, (x, y), r)
            pygame.draw.circle(self.screen, WHITE, (x, y), 3)
        for ghost in state.ghosts:
            x, y = self.cell_center(ghost)
            self._ghost((x, y), 18, (74, 147, 255) if state.powerup_active else RED)
        x, y = self.cell_center(state.pacman)
        mouth = .25 + .28 * (0.5 + .5 * math.sin(self._time * 10))
        self._pacman((x, y), 19, mouth, FLOOR)

    def _stat(self, rect, label, value, accent):
        self._panel(rect, color=(14, 27, 51), radius=11, shadow=False)
        self.draw_text(label.upper(), rect[0] + 12, rect[1] + 7, self.tiny_font, MUTED)
        self.draw_text(value, rect[0] + 12, rect[1] + 25, self.heading_font, accent)

    def draw_game(self, board, state, mode):
        self._tick()
        self.buttons = {}
        self._background()

        # One clean header row: no logo at the left to collide with the mode title.
        self.draw_text("CURRENT MODE", 170, 23, self.tiny_font, MUTED)
        self.draw_text(mode, 170, 42, self.heading_font, CYAN)
        self.draw_button("restart", "↻  RESTART", (735, 25, 120, 42),
                         fill=(25, 72, 65), accent=GREEN)
        self.draw_button("menu", "MAIN MENU", (865, 25, 105, 42),
                         fill=(61, 38, 57), accent=RED)

        self._stat((170, 95, 155, 54), "Score", state.score, YELLOW)
        self._stat((337, 95, 145, 54), "Turn", state.turns, CYAN)
        self._stat((494, 95, 155, 54), "Food left", len(state.foods), WHITE)
        st_color = GREEN if state.status == "WON" else RED if state.status == "LOST" else BLUE
        self._stat((661, 95, 309, 54), "Game status", state.status, st_color)

        self.draw_board(board, state)

        # Footer legend uses tile-matched Pac-Man mouth cut-out and distinct ghost silhouette.
        self._panel((170, 754, 800, 48), color=(13, 25, 47), radius=11, shadow=False)
        self._pacman((195, 778), 10, .5, (13, 25, 47))
        self.draw_text("PAC-MAN", 212, 768, self.tiny_font, WHITE)
        self._ghost((305, 778), 10, RED)
        self.draw_text("GHOST", 321, 768, self.tiny_font, WHITE)
        pygame.draw.circle(self.screen, FOOD, (402, 778), 3)
        self.draw_text("FOOD", 414, 768, self.tiny_font, WHITE)
        pygame.draw.circle(self.screen, POWER, (485, 778), 7)
        self.draw_text("POWER-UP", 500, 768, self.tiny_font, WHITE)
        if state.powerup_active:
            self.draw_text(f"POWER ACTIVE: {state.powerup_timer}", 790, 768,
                           self.tiny_font, POWER, center=True)
        else:
            self.draw_text("MOVE: ARROWS / W A S D", 830, 768,
                           self.tiny_font, MUTED, center=True)

        if state.status in ("WON", "LOST"):
            self.draw_end_overlay(state)
        pygame.display.flip()

    def draw_end_overlay(self, state):
        shade = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        shade.fill((2, 7, 18, 205))
        self.screen.blit(shade, (0, 0))
        self._panel((245, 270, 510, 300), color=(14, 29, 54),
                    radius=22, border=(69, 112, 166))
        won = state.status == "WON"
        self.draw_text("MAZE CLEARED!" if won else "GAME OVER",
                       500, 337, self.title_font, GREEN if won else RED, center=True)
        self.draw_text("You collected every food dot." if won else "The Ghost caught Pac-Man.",
                       500, 383, self.small_font, MUTED, center=True)
        self.draw_text(f"SCORE  {state.score}", 405, 435, self.heading_font, YELLOW, center=True)
        self.draw_text(f"TURNS  {state.turns}", 590, 435, self.heading_font, CYAN, center=True)
        self.draw_button("restart", "↻  PLAY AGAIN", (300, 490, 185, 54),
                         fill=(24, 83, 69), accent=GREEN)
        self.draw_button("menu", "MAIN MENU", (515, 490, 185, 54),
                         fill=(63, 39, 58), accent=RED)

    def close(self):
        pygame.quit()
