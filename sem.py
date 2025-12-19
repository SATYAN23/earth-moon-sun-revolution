import pygame
import math
import os

i_icon = os.getcwd() + ".\sem.png"
icon = pygame.image.load(i_icon)
pygame.display.set_icon(icon)

pygame.display.set_caption("sun, earth and moon relationship")

pygame.init()
screen = pygame.display.set_mode((700, 700))

red = "#FF0000"
blue = (0, 0, 255)
lightgrey = (200, 200, 200)
black = (0, 0, 0)

earth_angular_orbit = 0
moon_angular_orbit = 0

clock = pygame.time.Clock()
center = (350, 350)

running = True

while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    earth_x = math.cos(earth_angular_orbit)* 280 + 350
    earth_y = -math.sin(earth_angular_orbit)* 280 + 350

    moon_x = math.cos(moon_angular_orbit)* 50 + earth_x
    moon_y = -math.sin(moon_angular_orbit)* 50 + earth_y

    earth_angular_orbit += 0.003
    moon_angular_orbit  += 0.036

    screen.fill(black)

    pygame.draw.circle(screen, red, center, 50)

    pygame.draw.circle(screen, blue, (int(earth_x), int(earth_y)), 25)

    pygame.draw.circle(screen, lightgrey, (int(moon_x), int(moon_y)), 10)

    pygame.display.flip()
    









    
    
        
