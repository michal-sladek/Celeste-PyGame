"""
Module houses an input function for testing that runs in parallel with the game.
Happens before automatic save file check
"""


import time
import pyautogui as pag


def run_test():
    """
    Runs through part of the first level and tests out the movement and if it's deterministic
    :return: None
    """
    # TEST MENU NAVIGATION
    time.sleep(2)
    pag.press('enter')
    time.sleep(0.2)
    pag.press('down')
    time.sleep(0.2)
    pag.press('down')
    time.sleep(0.2)
    pag.press('down')
    time.sleep(0.2)
    pag.press('up')
    time.sleep(0.2)
    pag.press('up')
    time.sleep(0.2)
    pag.press('up')
    time.sleep(0.2)

    # START TESTING GAME
    # RIGHT
    pag.press('enter')
    pag.keyDown('right')
    time.sleep(0.6)
    pag.keyDown('space')
    time.sleep(0.1)
    pag.keyUp('space')
    time.sleep(0.55)
    pag.keyDown('space')
    pag.keyUp('space')
    pag.keyDown('up')
    pag.keyDown('shift')
    time.sleep(0.05)
    pag.keyUp('shift')
    pag.keyUp('up')
    time.sleep(0.5)
    pag.keyUp('right')

    # LEFT
    pag.keyDown('up')
    pag.keyDown('space')
    pag.keyDown('left')
    pag.keyDown('shift')
    pag.keyUp('space')
    pag.keyUp('shift')
    pag.keyUp('up')
    pag.keyDown('up')
    pag.keyDown('shift')
    pag.keyUp('shift')
    pag.keyUp('up')
    pag.keyUp('left')

    # SAVE AND EXIT
    time.sleep(0.5)
    pag.press('escape')
    time.sleep(0.2)
    pag.press('down')
    time.sleep(0.2)
    pag.press('enter')


run_test()
