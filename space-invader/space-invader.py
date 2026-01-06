import pygame

# initialize pygame
pygame.init()

# Variables
SCREEN_SIZE = (800, 600)
BG_COLOR = (255, 255, 255)

# create screen
screen = pygame.display.set_mode(SCREEN_SIZE)

# create title
pygame.display.set_caption("Space Invader")

# set icon
icon = pygame.image.load("icon.png")

pygame.display.set_icon(icon)

# create game loop
running = True
while running:
    # exit strategy
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    screen.fill(BG_COLOR)

    # update the display
    pygame.display.update()