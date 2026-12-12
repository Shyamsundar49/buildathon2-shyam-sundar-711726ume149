import random
import pygame

# ---------- Setup ----------
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Orbit Dodge")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 76)

# Colours (R, G, B)
BG = (15, 18, 32)
WHITE = (245, 248, 255)
SHIP_COLOR = (0, 215, 180)
CELL_COLOR = (255, 200, 40)
METEOR_COLOR = (235, 65, 85)
DANGER_COLOR = (255, 100, 100)

SHIP_SPEED = 7


def spawn_cell():
    return pygame.Rect(random.randint(25, WIDTH - 50), -25, 24, 24)


def spawn_meteor():
    size = random.choice([32, 40, 48])
    return pygame.Rect(random.randint(20, WIDTH - size - 20), -size, size, size)


def reset_game():
    """Reset player, score, shield/lives, and falling objects."""
    global ship, score, lives, cell, meteor, cell_speed, meteor_speed
    ship = pygame.Rect(WIDTH // 2 - 24, HEIGHT - 75, 48, 48)
    score = 0
    lives = 3
    cell = spawn_cell()
    meteor = spawn_meteor()
    cell_speed = 5
    meteor_speed = 6


def draw_centered(text, use_font, color, y_pos):
    surf = use_font.render(text, True, color)
    screen.blit(surf, surf.get_rect(center=(WIDTH // 2, y_pos)))


reset_game()
state = "start"
running = True

# ---------- Game Loop ----------
while running:
    # 1. Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if state in ("start", "game_over"):
                reset_game()
                state = "playing"

    # 2. Update
    if state == "playing":
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            ship.x -= SHIP_SPEED
        if keys[pygame.K_RIGHT]:
            ship.x += SHIP_SPEED
        if keys[pygame.K_UP]:
            ship.y -= SHIP_SPEED
        if keys[pygame.K_DOWN]:
            ship.y += SHIP_SPEED
        ship.clamp_ip(screen.get_rect())

        cell.y += cell_speed
        meteor.y += meteor_speed

        if cell.top > HEIGHT:
            cell = spawn_cell()

        if meteor.top > HEIGHT:
            meteor = spawn_meteor()

        if ship.colliderect(cell):
            score += 1
            cell = spawn_cell()
            if score % 4 == 0:
                meteor_speed = min(13, meteor_speed + 1)

        if ship.colliderect(meteor):
            lives -= 1
            meteor = spawn_meteor()
            if lives <= 0:
                state = "game_over"

    # 3. Draw
    screen.fill(BG)

    if state == "start":
        draw_centered("ORBIT DODGE", big_font, SHIP_COLOR, 215)
        draw_centered("Arrow keys to move | Collect Yellow, Dodge Red", font, WHITE, 310)
        draw_centered("Press SPACE to start", font, CELL_COLOR, 365)

    elif state == "playing":
        pygame.draw.rect(screen, SHIP_COLOR, ship, border_radius=10)
        pygame.draw.ellipse(screen, CELL_COLOR, cell)
        pygame.draw.rect(screen, METEOR_COLOR, meteor, border_radius=6)

        screen.blit(font.render(f"Score: {score}", True, WHITE), (15, 12))
        screen.blit(font.render(f"Lives: {lives}", True, WHITE), (WIDTH - 135, 12))

    else:  # game_over
        draw_centered("GAME OVER", big_font, DANGER_COLOR, 215)
        draw_centered(f"Final Score: {score}", font, WHITE, 310)
        draw_centered("Press SPACE to play again", font, CELL_COLOR, 365)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()