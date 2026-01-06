import pygame

# init pygame
pygame.init()

SCREEN_SIZE = (800, 500)

# set screen
screen = pygame.display.set_mode(SCREEN_SIZE)

# Set title
pygame.display.set_caption("Ball")

# player position
dt = 0
player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)

# SET TIMER
clock = pygame.time.Clock()

# game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    # fill the screen
    screen.fill("silver")

    # render game here
    pygame.draw.circle(screen, "#033660", player_pos, 20)


    # move our circle
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        player_pos.y -= 300 * dt
    elif keys[pygame.K_DOWN]:
        player_pos.y += 300 * dt
    elif keys[pygame.K_LEFT]:
        player_pos.x -= 300 * dt
    elif keys[pygame.K_RIGHT]:
        player_pos.x += 300 * dt

    # update the display
    pygame.display.update()

    # set the clock/ delta time in seconds since the last frame
    dt = clock.tick(60) / 1000

