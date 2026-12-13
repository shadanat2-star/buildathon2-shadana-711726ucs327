import pygame
import sys

pygame.init()

WIDTH = 800
HEIGHT = 500

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ECHOBOUND")

BLACK = (12, 12, 25)
BLUE = (80, 180, 255)
WHITE = (255, 255, 255)

clock = pygame.time.Clock()

# Player
player = pygame.Rect(380, 400, 30, 30)

# Jump settings
ground_y = 400
velocity_y = 0
gravity = 0.7
jump_strength = -13
on_ground = True

font = pygame.font.SysFont("Arial", 28)

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Mouse click to jump
        if event.type == pygame.MOUSEBUTTONDOWN:
            if on_ground:
                velocity_y = jump_strength
                on_ground = False

        # Keyboard jump
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE or event.key == pygame.K_UP:
                if on_ground:
                    velocity_y = jump_strength
                    on_ground = False

    # Gravity
    velocity_y += gravity
    player.y += velocity_y

    # Ground collision
    if player.y >= ground_y:
        player.y = ground_y
        velocity_y = 0
        on_ground = True

    # Draw
    screen.fill(BLACK)

    pygame.draw.line(
        screen, WHITE,
        (0, 430), (WIDTH, 430), 2
    )

    pygame.draw.rect(
        screen, BLUE, player,
        border_radius=8
    )

    message = font.render(
        "TAP TO JUMP", True, WHITE
    )

    screen.blit(message, (320, 50))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()