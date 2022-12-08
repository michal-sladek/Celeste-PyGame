import pygame as pg
import sys
from settings import *
from level import Level


pg.init()
screen = pg.display.set_mode((screen_width, screen_height), pg.FULLSCREEN)
game_screen = pg.Surface((game_screen_width, game_screen_height))
clock = pg.time.Clock()
level = Level(level_map, game_screen)

foreground = pg.image.load('textures/foreground.png').convert()
screen.blit(foreground, (0, 0))

while True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()

    game_screen.fill('black')
    level.run()
    screen.blit(game_screen, (534, 138))

    pg.display.update()
    clock.tick(60)