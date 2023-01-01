"""
Holds all Tile related classes.
"""


import random
import pygame as pg
from settings import game_screen_height, game_screen_width


class Tile(pg.sprite.Sprite):
    """
    Regular tile object with an image.
    """
    def __init__(self, image, pos):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect(topleft=pos)

    def update(self, x_shift, y_shift):
        """
        Shifts the Tile on X and Y axis.
        :param x_shift: how much should Tile shift on X axis
        :param y_shift: how much should Tile shift on Y axis
        :return: None
        """
        self.rect.x += x_shift
        self.rect.y += y_shift


class WindTiles:
    """
    Class that handles the background wind effects.
    """
    def __init__(self, surface):
        self.display_surface = surface
        self.rects = []
        self.speeds = []
        self.initialise()

    def initialise(self):
        """
        Initialises all the rectangles used as wind effects in the background of the levels.
        :return: None
        """
        for _ in range(20):
            pos_x = random.randint(0, game_screen_width - 100)
            pos_y = random.randint(0, game_screen_height - 50)
            size_x = random.randint(50, 150)
            size_y = random.randint(15, 50)
            rectangle = pg.Rect(pos_x, pos_y, size_x, size_y)
            self.rects.append(rectangle)
            self.speeds.append(random.randint(2, 5))

    def update(self, x_shift, y_shift):
        """
        Shifts the WindTile on X and Y axis.
        :param x_shift: how much should WindTile shift on X axis
        :param y_shift: how much should WindTile shift on Y axis
        :return: None
        """
        for i, _ in enumerate(self.rects):
            self.rects[i].x += x_shift
            self.rects[i].y += y_shift

    def run(self):
        """
        Calculates if each rectangle is out of screen, if yes, it teleports so that it's back on screen.
        :return: None
        """
        for i, _ in enumerate(self.rects):
            self.rects[i].x += self.speeds[i]
            if self.rects[i].midleft[0] > game_screen_width:
                self.rects[i].midright = (0, self.rects[i].midright[1])
            elif self.rects[i].midright[0] < 0:
                self.rects[i].midleft = (game_screen_width, self.rects[i].midleft[1])
            if self.rects[i].midtop[1] > game_screen_height:
                self.rects[i].midbottom = (self.rects[i].midbottom[0], 0)
            elif self.rects[i].midbottom[1] < 0:
                self.rects[i].midtop = (self.rects[i].midtop[0], game_screen_height)

    def draw(self):
        """
        Draws all the wind rectangles.
        :return: None
        """
        for i, _ in enumerate(self.rects):
            pg.draw.rect(self.display_surface, (0, 0, 50), self.rects[i])


class SnowTiles:
    """
    Class that handles the foreground snow flake effects.
    """
    def __init__(self, surface):
        self.display_surface = surface
        self.rects = []
        self.locations = []
        self.variance = []
        self.initialise()

    def initialise(self):
        """
        Initialises all the rectangles used as snow effects in the background of the levels.
        :return: None
        """
        for _ in range(30):
            pos_x = random.randint(0, game_screen_width - 100)
            pos_y = random.randint(0, game_screen_height - 50)
            rectangle = pg.Rect(pos_x, pos_y, 6, 6)
            self.rects.append(rectangle)
            self.variance.append(random.randint(20, 50))
            if random.randint(0, 1) == 1:
                self.variance[-1] = -self.variance[-1]
            self.locations.append(0)

    def update(self, x_shift, y_shift):
        """
        Shifts the SnowTile on X and Y axis.
        :param x_shift: how much should SnowTile shift on X axis
        :param y_shift: how much should SnowTile shift on Y axis
        :return: None
        """
        for i, _ in enumerate(self.rects):
            self.rects[i].x += x_shift
            self.rects[i].y += y_shift

    def run(self):
        """
        Calculates if each rectangle is out of screen, if yes, it teleports so that it's back on screen.
        Also gives each snowflake up or down movement.
        :return: None
        """
        for i, _ in enumerate(self.rects):
            self.rects[i].x += 6
            y_move = random.randint(1, 3)
            if self.variance[i] > 0:
                if self.variance[i] - self.locations[i] <= y_move:
                    y_move = 1
                if self.variance[i] - self.locations[i] == y_move:
                    y_move = 0
                    self.variance[i] = - self.variance[i]
            else:
                y_move = -y_move
                if self.locations[i] - self.variance[i] <= -y_move:
                    y_move = -1
                if self.locations[i] - self.variance[i] == -y_move:
                    y_move = 0
                    self.variance[i] = - self.variance[i]

            self.rects[i].y += y_move
            self.locations[i] += y_move

            if self.rects[i].midright[0] < 0:
                self.rects[i].midleft = (game_screen_width, self.rects[i].midleft[1])
            elif self.rects[i].midleft[0] > game_screen_width:
                self.rects[i].midright = (0, self.rects[i].midright[1])
            if self.rects[i].midbottom[1] < 0:
                self.rects[i].midtop = (self.rects[i].midtop[0], game_screen_height)
            elif self.rects[i].midtop[1] > game_screen_height:
                self.rects[i].midbottom = (self.rects[i].midbottom[0], 0)

    def draw(self):
        """
        Draws all the snow rectangles.
        :return: None
        """
        for i, _ in enumerate(self.rects):
            pg.draw.rect(self.display_surface, (255, 241, 232), self.rects[i])
