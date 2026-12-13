
import pygame
import random

# ---------- Setup ----------
pygame.init()

WIDTH, HEIGHT = 800, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake and Ladder")

clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 30)
big_font = pygame.font.SysFont(None, 65)

# Colours
BG = (25, 30, 45)
WHITE = (255, 255, 255)
RED = (240, 70, 70)
BLUE = (60, 150, 255)
GREEN = (70, 200, 120)
YELLOW = (255, 220, 70)
BLACK = (20, 20, 20)

# Board settings
CELL = 55
BOARD_X = 120
BOARD_Y = 70

# Snakes: start -> end
snakes = {
    99: 54,
    70: 55,
    52: 42,
    25: 2,
    95: 72
}

# Ladders: start -> end
ladders = {
    4: 25,
    13: 46,
    33: 49,
    50: 69,
    63: 81,
    42: 63
}


def reset_game():
    global positions, current_player, dice, winner

    positions = [0, 0]
    current_player = 0
    dice = 0
    winner = None


def draw_text(text, the_font, color, x, y):
    surface = the_font.render(text, True, color)
    screen.blit(surface, surface.get_rect(center=(x, y)))


def get_cell(number):
    """Convert square number into screen coordinates."""

    if number == 0:
        return BOARD_X - 30, BOARD_Y + 9 * CELL + 25

    row = (number - 1) // 10
    col = (number - 1) % 10

    if row % 2 == 1:
        col = 9 - col

    x = BOARD_X + col * CELL + CELL // 2
    y = BOARD_Y + (9 - row) * CELL + CELL // 2

    return x, y


def draw_board():
    for number in range(1, 101):
        x, y = get_cell(number)

        rect = pygame.Rect(
            x - CELL // 2,
            y - CELL // 2,
            CELL,
            CELL
        )

        row = (number - 1) // 10
        col = (number - 1) % 10

        if row % 2 == 1:
            col = 9 - col

        color = (230, 240, 210) if (row + col) % 2 == 0 else (180, 220, 180)

        pygame.draw.rect(screen, color, rect)
        pygame.draw.rect(screen, BLACK, rect, 1)

        text = font.render(str(number), True, BLACK)
        screen.blit(text, (x - 20, y - 15))

    # Draw ladders
    for start, end in ladders.items():
        x1, y1 = get_cell(start)
        x2, y2 = get_cell(end)

        pygame.draw.line(screen, BLUE, (x1 - 7, y1), (x2 - 7, y2), 5)
        pygame.draw.line(screen, BLUE, (x1 + 7, y1), (x2 + 7, y2), 5)

        # Ladder rungs
        for i in range(1, 5):
            t = i / 5
            rx = x1 + (x2 - x1) * t
            ry = y1 + (y2 - y1) * t

            pygame.draw.line(
                screen, BLUE,
                (rx - 7, ry),
                (rx + 7, ry),
                3
            )

    # Draw snakes
    for start, end in snakes.items():
        x1, y1 = get_cell(start)
        x2, y2 = get_cell(end)

        pygame.draw.line(screen, RED, (x1, y1), (x2, y2), 8)
        pygame.draw.circle(screen, RED, (x1, y1), 12)
        pygame.draw.circle(screen, BLACK, (x1, y1), 12, 2)


def draw_players():
    colors = [RED, BLUE]

    for i in range(2):
        if positions[i] == 0:
            continue

        x, y = get_cell(positions[i])

        # Separate players slightly
        offset = -10 if i == 0 else 10

        pygame.draw.circle(
            screen,
            colors[i],
            (x + offset, y),
            12
        )

        pygame.draw.circle(
            screen,
            WHITE,
            (x + offset, y),
            12,
            2
        )


def roll_dice():
    global dice, current_player, winner

    dice = random.randint(1, 6)

    new_position = positions[current_player] + dice

    # Player must roll exact number to reach 100
    if new_position <= 100:
        positions[current_player] = new_position

        # Ladder
        if new_position in ladders:
            positions[current_player] = ladders[new_position]

        # Snake
        elif new_position in snakes:
            positions[current_player] = snakes[new_position]

        # Check winner
        if positions[current_player] == 100:
            winner = current_player
            return

    # Switch player
    current_player = 1 - current_player


# ---------- Game ----------
reset_game()

state = "start"
running = True

while running:

    # EVENTS
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE:

                if state == "start":
                    reset_game()
                    state = "playing"

                elif state == "playing":
                    roll_dice()

                elif state == "game_over":
                    reset_game()
                    state = "playing"

    # DRAW
    screen.fill(BG)

    if state == "start":

        draw_text("SNAKE AND LADDER", big_font, YELLOW, WIDTH // 2, 220)
        draw_text("Two Player Board Game", font, WHITE, WIDTH // 2, 300)
        draw_text("Player 1: RED     Player 2: BLUE", font, WHITE, WIDTH // 2, 360)
        draw_text("Press SPACE to start", font, GREEN, WIDTH // 2, 440)

    elif state == "playing":

        draw_board()
        draw_players()

        draw_text(
            "SNAKE AND LADDER",
            big_font,
            YELLOW,
            WIDTH // 2,
            30
        )

        draw_text(
            f"Player {current_player + 1}'s Turn",
            font,
            WHITE,
            650,
            180
        )

        draw_text(
            f"Dice: {dice}",
            big_font,
            YELLOW,
            650,
            260
        )

        draw_text(
            f"Player 1: {positions[0]}",
            font,
            RED,
            650,
            340
        )

        draw_text(
            f"Player 2: {positions[1]}",
            font,
            BLUE,
            650,
            390
        )

        draw_text(
            "Press SPACE to roll dice",
            font,
            WHITE,
            650,
            470
        )

        draw_text(
            "Reach 100 to win!",
            font,
            GREEN,
            650,
            520
        )

        if winner is not None:
            state = "game_over"

    elif state == "game_over":

        draw_board()
        draw_players()

        draw_text("GAME OVER!", big_font, YELLOW, WIDTH // 2, 630)

        draw_text(
            f"PLAYER {winner + 1} WINS!",
            big_font,
            GREEN,
            WIDTH // 2,
            570
        )

        draw_text(
            "Press SPACE to play again",
            font,
            WHITE,
            WIDTH // 2,
            670
        )

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
