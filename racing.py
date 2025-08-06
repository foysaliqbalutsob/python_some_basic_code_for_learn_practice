import pygame
import random

pygame.init()

# Screen setup
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🚗 Car Racing Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 28)

# Colors
WHITE = (255, 255, 255)
GRAY = (50, 50, 50)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)

# Load car images
player_car = pygame.Surface((40, 70))
player_car.fill(YELLOW)

enemy_car = pygame.Surface((40, 70))
enemy_car.fill(RED)

# Player Car
player_x = WIDTH // 2 - 20
player_y = HEIGHT - 100
player_speed = 5

# Enemy Cars
enemy_list = []
enemy_speed = 4

def create_enemy():
    x = random.randint(60, WIDTH - 100)
    y = random.randint(-150, -70)
    return pygame.Rect(x, y, 40, 70)

for _ in range(3):
    enemy_list.append(create_enemy())

# Game loop
score = 0
running = True
while running:
    clock.tick(60)
    screen.fill(GRAY)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Key press
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 50:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < WIDTH - 90:
        player_x += player_speed

    # Draw player
    screen.blit(player_car, (player_x, player_y))

    # Draw and move enemies
    for enemy in enemy_list:
        enemy.y += enemy_speed
        screen.blit(enemy_car, (enemy.x, enemy.y))

        # Collision
        if pygame.Rect(player_x, player_y, 40, 70).colliderect(enemy):
            game_over_text = font.render("Game Over!", True, WHITE)
            screen.blit(game_over_text, (WIDTH // 2 - 80, HEIGHT // 2))
            pygame.display.update()
            pygame.time.wait(2000)
            running = False

        # Reset enemy when off screen
        if enemy.y > HEIGHT:
            enemy_list.remove(enemy)
            enemy_list.append(create_enemy())
            score += 1
            enemy_speed += 0.2  # Increase difficulty

    # Road lines
    for y in range(0, HEIGHT, 40):
        pygame.draw.line(screen, WHITE, (WIDTH//2, y), (WIDTH//2, y + 20), 2)

    # Score
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    pygame.display.update()

pygame.quit()
