import pygame
import random

# Initial Setup
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("☂️ Weather Defender - Save the Kids!")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)

# Colors
WHITE = (255, 255, 255)
BLUE = (120, 180, 255)
GRAY = (80, 80, 80)

# Assets
kid_img = pygame.Surface((40, 60), pygame.SRCALPHA)
pygame.draw.ellipse(kid_img, (255, 200, 200), [0, 0, 40, 60])

umbrella_img = pygame.Surface((80, 20), pygame.SRCALPHA)
pygame.draw.arc(umbrella_img, (255, 0, 0), [0, 0, 80, 40], 0, 3.14, 5)

raindrop_img = pygame.Surface((5, 10), pygame.SRCALPHA)
pygame.draw.rect(raindrop_img, BLUE, [0, 0, 5, 10])

# Classes
class Kid:
    def __init__(self, x):
        self.x = x
        self.y = HEIGHT - 70
        self.wet = False

    def draw(self):
        screen.blit(kid_img, (self.x, self.y))
        if self.wet:
            wet_overlay = pygame.Surface((40, 60), pygame.SRCALPHA)
            wet_overlay.fill((0, 0, 255, 80))
            screen.blit(wet_overlay, (self.x, self.y))

class Raindrop:
    def __init__(self):
        self.x = random.randint(0, WIDTH)
        self.y = random.randint(-100, -10)
        self.speed = random.randint(4, 8)

    def update(self):
        self.y += self.speed

    def draw(self):
        screen.blit(raindrop_img, (self.x, self.y))

class Umbrella:
    def __init__(self):
        self.x = WIDTH // 2

    def update(self, mouse_x):
        self.x = mouse_x - 40

    def draw(self):
        screen.blit(umbrella_img, (self.x, HEIGHT - 100))

# Setup
kids = [Kid(x) for x in range(100, WIDTH - 40, 150)]
raindrops = [Raindrop() for _ in range(20)]
umbrella = Umbrella()
score = 0
lives = 5

# Game Loop
running = True
while running:
    clock.tick(60)
    screen.fill(GRAY)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    umbrella.update(pygame.mouse.get_pos()[0])
    umbrella.draw()

    for kid in kids:
        kid.draw()

    for drop in raindrops:
        drop.update()
        drop.draw()
        if drop.y > HEIGHT - 80:
            hit = False
            for kid in kids:
                if kid.x < drop.x < kid.x + 40:
                    if not (umbrella.x < drop.x < umbrella.x + 80):
                        if not kid.wet:
                            kid.wet = True
                            lives -= 1
                    else:
                        score += 1
                    hit = True
                    break
            drop.y = random.randint(-100, -10)
            drop.x = random.randint(0, WIDTH)

    screen.blit(font.render(f"Score: {score}", True, WHITE), (10, 10))
    screen.blit(font.render(f"Lives: {lives}", True, WHITE), (WIDTH - 120, 10))

    if lives <= 0:
        game_over = font.render("Game Over! Close to exit.", True, (255, 0, 0))
        screen.blit(game_over, (WIDTH // 2 - 150, HEIGHT // 2))

    pygame.display.flip()

pygame.quit()
