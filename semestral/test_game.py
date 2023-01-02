# pylint: disable=no-member
"""
Module used for testing the functions and methods whos results are harder to see inside of the game
"""


import os
import multiprocessing as mp
import pygame as pg
import pytest as pt
from support import import_levels
from level import Level
from menu import Menu

pg.init()
import_levels('levels')

def test_calculate_level_idx():
    """
    Tests if the calculation of top left corner of the screen is correct.
    :return: None
    """
    screen = pg.display.set_mode((1, 1))
    level = Level(0, screen)

    level.current_level = 0
    x, y = level.calculate_level_idx()
    assert x == -78 and y == -156
    level.current_level = 1
    x, y = level.calculate_level_idx()
    assert x == -1422 and y == -156
    level.current_level = 2
    x, y = level.calculate_level_idx()
    assert x == 0 and y == -828


def test_locations():
    """
    Tests designed to make sure that spawn location and exit locations on the levels are correct.
    :return: None
    """
    screen = pg.display.set_mode((1, 1))
    level2 = Level(0, screen)
    assert level2.spawn_x == 402 and level2.spawn_y == 708
    assert level2.exit.sprite.rect.x == -78 and level2.exit.sprite.rect.y == 84
    level2.swap_to_next_level()
    assert level2.spawn_x == 402 and level2.spawn_y == 612
    assert level2.exit.sprite.rect.x == -1422 and level2.exit.sprite.rect.y == 612
    level2.swap_to_next_level()
    assert level2.spawn_x == 48 and level2.spawn_y == 612
    assert level2.exit.sprite.rect.x == 720 and level2.exit.sprite.rect.y == -828


def test_turn_numtime_into_dict():
    """
    Tests for turning num into a dictionary of strings for menu render.
    :return: None
    """
    screen = pg.display.set_mode((1, 1))
    menu = Menu(screen)

    assert menu.turn_numtime_into_dict(52424) == {'H': '0', 'M': '14', 'S': '33.73'}
    assert menu.turn_numtime_into_dict(86246) == {'H': '0', 'M': '23', 'S': '57.43'}
    assert menu.turn_numtime_into_dict(3600) == {'H': '0', 'M': '1', 'S': '00.00'}
    assert menu.turn_numtime_into_dict(1) == {'H': '0', 'M': '0', 'S': '0.02'}
    assert menu.turn_numtime_into_dict(426) == {'H': '0', 'M': '0', 'S': '7.10'}
    assert menu.turn_numtime_into_dict(58456524) == {'H': '270', 'M': '37', 'S': '55.40'}
    assert menu.turn_numtime_into_dict(60) == {'H': '0', 'M': '0', 'S': '1.00'}
    assert menu.turn_numtime_into_dict(61) == {'H': '0', 'M': '0', 'S': '1.02'}
    assert menu.turn_numtime_into_dict(4928) == {'H': '0', 'M': '1', 'S': '22.13'}
    assert menu.turn_numtime_into_dict(64534658648) == {'H': '298771', 'M': '34', 'S': '04.13'}
    assert menu.turn_numtime_into_dict(2546) == {'H': '0', 'M': '0', 'S': '42.43'}
    assert menu.turn_numtime_into_dict(6) == {'H': '0', 'M': '0', 'S': '0.10'}
    assert menu.turn_numtime_into_dict(219661) == {'H': '1', 'M': '01', 'S': '01.02'}


def execute(process):
    """
    Executes a process.
    :param process: process to be executed
    :return:
    """
    os.system(f'python3 {process}')


@pt.mark.xfail
def test_run():
    """
    Runs through part of the first level and tests movement, timer, save files and death count.
    :return: None
    """
    with mp.Pool(processes=2) as process:
        process.map(execute, ['main.py', './tests/run_test_pre_save.py'])

    strn = ['current_level=0\n',
            'player_deaths=1\n',
            'time=280\n',
            'player_x=306\n',
            'player_y=378\n',
            'top_left_corner_x=-320\n',
            'top_left_corner_y=-156\n',
            'empty=0']
    with open('save/save_file.txt', encoding="utf-8") as f:
        file = f.readlines()
        assert strn == file

    with mp.Pool(processes=2) as process:
        process.map(execute, ['main.py', './tests/run_test_post_save.py'])

    strn = ['current_level=0\n',
            'player_deaths=1\n',
            'time=380\n',
            'player_x=570\n',
            'player_y=282\n',
            'top_left_corner_x=-540\n',
            'top_left_corner_y=-156\n',
            'empty=0']
    with open('save/save_file.txt', encoding="utf-8") as f:
        file = f.readlines()
        assert strn == file
