import pygame

# initialize pygame
pygame.init()

# Variables
SCREEN_SIZE = (800, 600)
BG_COLOR = (0, 0 ,0) #black color

# create screen
screen = pygame.display.set_mode(SCREEN_SIZE)

# create title
pygame.display.set_caption("Space Invader")

# set icon
icon = pygame.image.load("icon.png")

pygame.display.set_icon(icon)

# create players
player_img = pygame.image.load("shooter.png")
player_x_pos = 330
player_y_pos = 480


# player function
def player(x, y):
    # blit means to draw, screen.blit draws to the screen
    screen.blit(player_img, (x, y))
    

# create game loop
running = True
while running:
    # exit strategy
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    screen.fill(BG_COLOR)

    # always call the draw function after the screen fills
    player(player_x_pos, player_y_pos)

    # update the display
    pygame.display.update()