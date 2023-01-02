"""
Module houses an input function for testing that runs in parallel with the game.
Happens after automatic save file check
"""


import time
import pyautogui as pag


def run_test():
    """
    Runs through part of the first level just after saving the game.
    :return: None
    """
    # MENU NAVIGATION
    time.sleep(2)
    pag.press('enter')
    time.sleep(0.2)
    pag.press('down')
    time.sleep(0.2)

    # START TESTING GAME
    pag.press('enter')
    pag.keyDown('up')
    pag.keyDown('space')
    pag.keyDown('right')
    pag.keyDown('shift')
    pag.keyUp('space')
    pag.keyUp('shift')
    pag.keyUp('up')
    pag.keyDown('shift')
    pag.keyUp('shift')
    pag.keyUp('right')

    # NAVIGATE MENU - RETURN TO GAME
    time.sleep(0.2)
    pag.press('escape')
    time.sleep(0.2)
    pag.press('down')
    time.sleep(0.2)
    pag.press('down')
    time.sleep(0.2)
    pag.press('up')
    time.sleep(0.2)
    pag.press('up')
    time.sleep(0.2)
    pag.press('enter')
    time.sleep(0.5)

    # EXIT GAME
    pag.press('escape')
    time.sleep(0.2)
    pag.press('down')
    time.sleep(0.2)
    pag.press('enter')


run_test()
