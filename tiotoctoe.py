import pygame
import sys

pygame.init()

# Screen size and colors
WIDTH, HEIGHT = 600, 600
LINE_COLOR = (23, 145, 135)
BG_COLOR = (28, 170, 156)
LINE_WIDTH = 15
CROSS_COLOR = (66, 66, 66)
CIRCLE_COLOR = (239, 231, 200)
CROSS_WIDTH = 25
CIRCLE_WIDTH = 15
RADIUS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Tic Tac Toe')

screen.fill(BG_COLOR)

# Board setup: 3x3 grid, 0-empty, 1-player1(X), 2-player2(O)
board = [[0]*3 for _ in range(3)]

# Draw grid lines
def draw_lines():
    # Horizontal
    pygame.draw.line(screen, LINE_COLOR, (0, HEIGHT//3), (WIDTH, HEIGHT//3), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (0, 2*HEIGHT//3), (WIDTH, 2*HEIGHT//3), LINE_WIDTH)
    # Vertical
    pygame.draw.line(screen, LINE_COLOR, (WIDTH//3, 0), (WIDTH//3, HEIGHT), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (2*WIDTH//3, 0), (2*WIDTH//3, HEIGHT), LINE_WIDTH)

draw_lines()

# Draw X and O on board
def draw_figures():
    for row in range(3):
        for col in range(3):
            if board[row][col] == 1:
                # Draw X
                start_desc = (col * WIDTH//3 + 55, row * HEIGHT//3 + 55)
                end_desc = (col * WIDTH//3 + WIDTH//3 - 55, row * HEIGHT//3 + HEIGHT//3 - 55)
                pygame.draw.line(screen, CROSS_COLOR, start_desc, end_desc, CROSS_WIDTH)
                start_asc = (col * WIDTH//3 + 55, row * HEIGHT//3 + HEIGHT//3 - 55)
                end_asc = (col * WIDTH//3 + WIDTH//3 - 55, row * HEIGHT//3 + 55)
                pygame.draw.line(screen, CROSS_COLOR, start_asc, end_asc, CROSS_WIDTH)
            elif board[row][col] == 2:
                # Draw O
                center = (col * WIDTH//3 + WIDTH//6, row * HEIGHT//3 + HEIGHT//6)
                pygame.draw.circle(screen, CIRCLE_COLOR, center, RADIUS, CIRCLE_WIDTH)

# Check for win
def check_win(player):
    # Check rows
    for row in range(3):
        if board[row][0] == board[row][1] == board[row][2] == player:
            draw_horizontal_win_line(row, player)
            return True

    # Check cols
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] == player:
            draw_vertical_win_line(col, player)
            return True

    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] == player:
        draw_desc_diagonal(player)
        return True

    if board[0][2] == board[1][1] == board[2][0] == player:
        draw_asc_diagonal(player)
        return True

    return False

# Draw winning lines
def draw_horizontal_win_line(row, player):
    posY = row * HEIGHT//3 + HEIGHT//6
    color = CROSS_COLOR if player == 1 else CIRCLE_COLOR
    pygame.draw.line(screen, color, (15, posY), (WIDTH - 15, posY), 15)

def draw_vertical_win_line(col, player):
    posX = col * WIDTH//3 + WIDTH//6
    color = CROSS_COLOR if player == 1 else CIRCLE_COLOR
    pygame.draw.line(screen, color, (posX, 15), (posX, HEIGHT - 15), 15)

def draw_desc_diagonal(player):
    color = CROSS_COLOR if player == 1 else CIRCLE_COLOR
    pygame.draw.line(screen, color, (15, 15), (WIDTH - 15, HEIGHT - 15), 15)

def draw_asc_diagonal(player):
    color = CROSS_COLOR if player == 1 else CIRCLE_COLOR
    pygame.draw.line(screen, color, (15, HEIGHT - 15), (WIDTH - 15, 15), 15)

# Check if board is full
def is_board_full():
    for row in board:
        if 0 in row:
            return False
    return True

# Draw the "Draw!" design (hexagon + text)
def draw_draw_design():
    screen.fill(BG_COLOR)

    center_x = WIDTH // 2
    center_y = HEIGHT // 2
    size = 80

    points = []
    for i in range(6):
        angle_deg = 60 * i - 30
        angle_rad = angle_deg * 3.14159 / 180
        x = center_x + size * pygame.math.cos(angle_rad)
        y = center_y + size * pygame.math.sin(angle_rad)
        points.append((x, y))

    pygame.draw.polygon(screen, (100, 149, 237), points)  # Cornflower blue fill
    pygame.draw.polygon(screen, (25, 25, 112), points, 5)  # Dark blue border

    font = pygame.font.SysFont(None, 72)
    text_surface = font.render("Draw!", True, (255, 255, 255))
    text_rect = text_surface.get_rect(center=(center_x, center_y))
    screen.blit(text_surface, text_rect)

# Reset the game
def reset_game():
    global board, game_over, player
    board = [[0]*3 for _ in range(3)]
    screen.fill(BG_COLOR)
    draw_lines()
    game_over = False
    player = 1

player = 1
game_over = False

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
            mouseX = event.pos[0]  # X coordinate
            mouseY = event.pos[1]  # Y coordinate

            clicked_row = mouseY // (HEIGHT // 3)
            clicked_col = mouseX // (WIDTH // 3)

            if board[clicked_row][clicked_col] == 0:
                board[clicked_row][clicked_col] = player
                if check_win(player):
                    game_over = True
                elif is_board_full():
                    game_over = True
                    draw_draw_design()
                else:
                    player = 2 if player == 1 else 1

    draw_figures()

    # If game over by win, show message on top
    if game_over and not is_board_full():
        font = pygame.font.SysFont(None, 48)
        win_text = f"Player {player} wins!"
        text_surface = font.render(win_text, True, (255, 255, 255))
        text_rect = text_surface.get_rect(center=(WIDTH // 2, 30))
        screen.blit(text_surface, text_rect)

    # If game over by draw, draw_draw_design() already called

    # Restart game by pressing R key
    keys = pygame.key.get_pressed()
    if keys[pygame.K_r]:
        reset_game()

    pygame.display.update()
