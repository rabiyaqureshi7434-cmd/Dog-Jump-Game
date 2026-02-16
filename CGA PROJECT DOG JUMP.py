import pygame
import sys
import random

pygame.init()

# ================= SCREEN =================
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dog Jump Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

# ================= COLORS =================
SKY = (180, 230, 250)
GROUND_COLOR = (60, 160, 60)
BROWN = (160, 82, 45)
DARK_BROWN = (120, 60, 20)
WHITE = (255, 255, 255)

# ================= GAME STATES =================
PLAYING = 0
GAME_OVER = 1
game_state = PLAYING

# ================= DOG =================
dog = pygame.Rect(100, 240, 60, 40)
velocity_y = 0
gravity = 0.9
jump_power = -15
on_ground = True

# ================= GROUND =================
ground = pygame.Rect(0, 300, WIDTH, 100)

# ================= OBSTACLE =================
obstacle = pygame.Rect(900, 270, 30, 30)
obstacle_speed = 6

# ================= SCORE =================
score = 0

# ================= DOG DRAW =================
def draw_dog(surface, rect):
    x, y, w, h = rect

    pygame.draw.ellipse(surface, BROWN, (x, y+10, w, h-10))     # body
    pygame.draw.circle(surface, BROWN, (x+w+8, y+18), 10)      # head
    pygame.draw.circle(surface, DARK_BROWN, (x+w+4, y+10), 5) # ear
    pygame.draw.rect(surface, DARK_BROWN, (x+10, y+h-5, 6, 15))
    pygame.draw.rect(surface, DARK_BROWN, (x+30, y+h-5, 6, 15))
    pygame.draw.line(surface, DARK_BROWN, (x-5, y+18), (x-15, y+10), 3)

# ================= RESET =================
def reset_game():
    global velocity_y, on_ground, score, game_state
    dog.x, dog.y = 100, 240
    obstacle.x = WIDTH + 200
    velocity_y = 0
    on_ground = True
    score = 0
    game_state = PLAYING

# ================= GAME LOOP =================
running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and on_ground and game_state == PLAYING:
                velocity_y = jump_power
                on_ground = False

            if event.key == pygame.K_r and game_state == GAME_OVER:
                reset_game()

    if game_state == PLAYING:
        # Jump physics
        velocity_y += gravity
        dog.y += velocity_y

        # Ground collision
        if dog.bottom >= ground.top:
            dog.bottom = ground.top
            velocity_y = 0
            on_ground = True

        # Obstacle move
        obstacle.x -= obstacle_speed
        if obstacle.right < 0:
            obstacle.x = WIDTH + random.randint(200, 400)
            score += 1

        # Collision
        if dog.colliderect(obstacle):
            game_state = GAME_OVER

    # ================= DRAW =================
    screen.fill(SKY)
    pygame.draw.rect(screen, GROUND_COLOR, ground)
    draw_dog(screen, dog)
    pygame.draw.rect(screen, (200, 50, 50), obstacle)

    screen.blit(font.render(f"Score: {score}", True, (0, 0, 0)), (20, 20))

    if game_state == GAME_OVER:
        screen.blit(font.render("GAME OVER", True, WHITE), (300, 150))
        screen.blit(font.render("Press R to Restart", True, WHITE), (250, 190))

    pygame.display.update()
