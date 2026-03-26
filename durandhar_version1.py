import pygame
import sys
import random

pygame.init()

# Screen
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Durandar - Rise of a Warrior")

clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)
RED = (200, 0, 0)
GREEN = (0, 200, 0)
BLACK = (0, 0, 0)
BLUE = (0, 0, 200)

# Player
player_size = 50
player_x = WIDTH // 2
player_y = HEIGHT // 2
player_speed = 5
player_health = 100

# Enemy
enemy_size = 50
enemy_x = random.randint(0, WIDTH - enemy_size)
enemy_y = random.randint(0, HEIGHT - enemy_size)
enemy_speed = 2
enemy_health = 50

# Attack
attack_range = 60
attack_damage = 10
enemy_damage = 1

font = pygame.font.SysFont(None, 30)

def draw_health_bar(x, y, health, max_health, color):
    ratio = health / max_health
    pygame.draw.rect(screen, RED, (x, y, 100, 10))
    pygame.draw.rect(screen, color, (x, y, 100 * ratio, 10))

def reset_enemy():
    global enemy_x, enemy_y, enemy_health
    enemy_x = random.randint(0, WIDTH - enemy_size)
    enemy_y = random.randint(0, HEIGHT - enemy_size)
    enemy_health = 50

# Game Loop
running = True
while running:
    clock.tick(60)
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        player_x += player_speed
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        player_y -= player_speed
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        player_y += player_speed

    # Keep inside screen
    player_x = max(0, min(WIDTH - player_size, player_x))
    player_y = max(0, min(HEIGHT - player_size, player_y))

    # Enemy follows player
    if player_x > enemy_x:
        enemy_x += enemy_speed
    elif player_x < enemy_x:
        enemy_x -= enemy_speed

    if player_y > enemy_y:
        enemy_y += enemy_speed
    elif player_y < enemy_y:
        enemy_y -= enemy_speed

    # Attack
    if keys[pygame.K_SPACE]:
        distance = ((player_x - enemy_x)**2 + (player_y - enemy_y)**2) ** 0.5
        if distance < attack_range:
            enemy_health -= attack_damage

    # Enemy hits player
    distance = ((player_x - enemy_x)**2 + (player_y - enemy_y)**2) ** 0.5
    if distance < 40:
        player_health -= enemy_damage

    # Respawn enemy
    if enemy_health <= 0:
        reset_enemy()

    # Game Over
    if player_health <= 0:
        text = font.render("Game Over!", True, BLACK)
        screen.blit(text, (WIDTH//2 - 50, HEIGHT//2))
        pygame.display.flip()
        pygame.time.delay(2000)
        running = False

    # Draw player & enemy
    pygame.draw.rect(screen, BLUE, (player_x, player_y, player_size, player_size))
    pygame.draw.rect(screen, RED, (enemy_x, enemy_y, enemy_size, enemy_size))

    # Health bars
    draw_health_bar(10, 10, player_health, 100, GREEN)
    draw_health_bar(WIDTH - 110, 10, enemy_health, 50, GREEN)

    # Title
    title = font.render("Durandar: Fight to Rise", True, BLACK)
    screen.blit(title, (WIDTH//2 - 100, 10))

    pygame.display.flip()

pygame.quit()
sys.exit()
