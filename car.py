import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Car Racing Game")

WHITE = (255, 255, 255)
YELLOW = (255, 255, 0) 
BLACK = (0, 0, 0)
GRAY = (169, 169, 169)
RED = (255, 0, 0)

clock = pygame.time.Clock()
speed = 5

# Car size
player_car_width, player_car_height = 50, 100

def draw_road():
    screen.fill(GRAY)
    pygame.draw.rect(screen, BLACK, (50, 0, 300, HEIGHT))
    for i in range(0, HEIGHT, 40):
        pygame.draw.rect(screen, WHITE, (195, i, 10, 20))

player_x = 175
player_y = 480

enemy_x = random.randint(60, 290)
enemy_y = -100

def game_over():
    font = pygame.font.SysFont(None, 60)
    text = font.render("Game Over", True, RED)
    screen.blit(text, (100, HEIGHT//2))
    pygame.display.update()
    pygame.time.wait(2000)
    pygame.quit()
    sys.exit()

while True:
    screen.fill(WHITE)
    draw_road()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 60:
        player_x -= 5
    if keys[pygame.K_RIGHT] and player_x < 290:
        player_x += 5

    enemy_y += speed
    if enemy_y > HEIGHT:
        enemy_y = -100
        enemy_x = random.randint(60, 290)

    player_rect = pygame.Rect(player_x, player_y, player_car_width, player_car_height)
    enemy_rect = pygame.Rect(enemy_x, enemy_y, player_car_width, player_car_height)
    if player_rect.colliderect(enemy_rect):
        game_over()

    # Draw player and enemy as rectangles
    pygame.draw.rect(screen, RED, player_rect)
    pygame.draw.rect(screen, YELLOW, enemy_rect)


    pygame.display.update()
    clock.tick(60)
