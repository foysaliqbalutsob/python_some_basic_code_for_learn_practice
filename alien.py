import pygame
import random
import sys

pygame.init()

# Screen size
WIDTH, HEIGHT = 480, 640
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Shooter / Alien Invasion")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

clock = pygame.time.Clock()
FPS = 60

# Player (spaceship)
player_width, player_height = 50, 40
player_x = WIDTH // 2 - player_width // 2
player_y = HEIGHT - player_height - 10
player_speed = 5

# Bullet
bullet_width, bullet_height = 5, 10
bullet_speed = 7
bullets = []

# Bullet cooldown control
bullet_cooldown = 20  # frames to wait between shots
bullet_timer = 0

# Alien
alien_width, alien_height = 40, 30
alien_speed = 2
aliens = []
spawn_delay = 40  # frames between alien spawns
spawn_counter = 0

score = 0
level = 1

font = pygame.font.SysFont(None, 30)

def draw_player(x, y):
    pygame.draw.polygon(screen, GREEN, [
        (x, y + player_height),
        (x + player_width // 2, y),
        (x + player_width, y + player_height)
    ])

def draw_bullet(x, y):
    pygame.draw.rect(screen, RED, (x, y, bullet_width, bullet_height))

def draw_alien(x, y):
    pygame.draw.rect(screen, WHITE, (x, y, alien_width, alien_height))

def show_text(text, x, y):
    img = font.render(text, True, WHITE)
    screen.blit(img, (x, y))

def game_over():
    over_font = pygame.font.SysFont(None, 60)
    text = over_font.render("Game Over!", True, RED)
    screen.blit(text, (WIDTH // 2 - 100, HEIGHT // 2 - 30))
    pygame.display.update()
    pygame.time.wait(3000)
    pygame.quit()
    sys.exit()

running = True
while running:
    clock.tick(FPS)
    screen.fill(BLACK)

    # Spawn aliens periodically
    spawn_counter += 1
    if spawn_counter >= spawn_delay:
        spawn_counter = 0
        alien_x = random.randint(0, WIDTH - alien_width)
        alien_y = -alien_height
        aliens.append([alien_x, alien_y])

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # Player movement
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < WIDTH - player_width:
        player_x += player_speed

    # Bullet cooldown timer update
    if bullet_timer > 0:
        bullet_timer -= 1

    # Shoot bullet with cooldown
    if keys[pygame.K_SPACE] and bullet_timer == 0:
        if len(bullets) < 5:
            bullet_x = player_x + player_width // 2 - bullet_width // 2
            bullet_y = player_y
            bullets.append([bullet_x, bullet_y])
            bullet_timer = bullet_cooldown

    # Update bullets
    for bullet in bullets[:]:
        bullet[1] -= bullet_speed
        if bullet[1] < -bullet_height:
            bullets.remove(bullet)

    # Update aliens
    for alien in aliens[:]:
        alien[1] += alien_speed
        if alien[1] > HEIGHT:
            aliens.remove(alien)
            score = max(0, score - 1)  # penalty: স্কোর ১ করে কমাও, কিন্তু নেগেটিভ হবে না

    # Collision detection: bullet hits alien
    for bullet in bullets[:]:
        bullet_rect = pygame.Rect(bullet[0], bullet[1], bullet_width, bullet_height)
        for alien in aliens[:]:
            alien_rect = pygame.Rect(alien[0], alien[1], alien_width, alien_height)
            if bullet_rect.colliderect(alien_rect):
                bullets.remove(bullet)
                aliens.remove(alien)
                score += 1

                # Increase level every 5 kills
                if score % 5 == 0:
                    level += 1
                    alien_speed += 0.5
                    if spawn_delay > 10:
                        spawn_delay -= 2
                break

    # Draw everything
    draw_player(player_x, player_y)
    for bullet in bullets:
        draw_bullet(bullet[0], bullet[1])
    for alien in aliens:
        draw_alien(alien[0], alien[1])

    # Show score and level
    show_text(f"Score: {score}", 10, 10)
    show_text(f"Level: {level}", WIDTH - 100, 10)

    pygame.display.update()

pygame.quit()
