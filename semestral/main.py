# pylint: disable=no-member
"""
Responsible for running the whole game loop.
"""


import sys
import pygame as pg
import settings as st
from level import Level
from menu import Menu
from support import import_levels, import_save_file, check_needed_files


pg.init()
missing = check_needed_files()
if len(missing) != 0:
    for i in missing:
        print(i)
    sys.exit()
st.init_levels()
import_levels('levels')
st.init_menu_global()

screen = pg.display.set_mode((st.screen_width, st.screen_height), pg.FULLSCREEN)
game_screen = pg.Surface((st.game_screen_width, st.game_screen_height))
clock = pg.time.Clock()
level = Level(0, game_screen)
import_save_file()
menu = Menu(game_screen)

foreground = pg.image.load('textures/foreground.png').convert()
screen.blit(foreground, (0, 0))

while True:
    st.events = pg.event.get()
    for event in st.events:
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()

    game_screen.fill('black')
    if st.menu:
        menu.run(level)
    else:
        level.run()
    screen.blit(game_screen, (534, 138))

    pg.display.update()
    clock.tick(60)
