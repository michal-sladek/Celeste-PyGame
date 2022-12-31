import pygame as pg
import random
from settings import game_screen_height, game_screen_width


class Tile(pg.sprite.Sprite):
    def __init__(self, image, pos):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect(topleft=pos)

    def update(self, x_shift, y_shift):
        self.rect.x += x_shift
        self.rect.y += y_shift


class WindTiles:
    def __init__(self, surface):
        self.display_surface = surface
        self.rects = []
        self.speeds = []
        self.initialise()

    def initialise(self):
        for i in range(20):
            pos_x = random.randint(0, game_screen_width - 100)
            pos_y = random.randint(0, game_screen_height - 50)
            size_x = random.randint(50, 150)
            size_y = random.randint(15, 50)
            rectangle = pg.Rect(pos_x, pos_y, size_x, size_y)
            self.rects.append(rectangle)
            self.speeds.append(random.randint(2, 5))

    def update(self, x_shift, y_shift):
        for i in range(len(self.rects)):
            self.rects[i].x += x_shift
            self.rects[i].y += y_shift

    def run(self):
        for i in range(len(self.rects)):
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
        for i in range(len(self.rects)):
            pg.draw.rect(self.display_surface, (0, 0, 50), self.rects[i])


class SnowTiles:
    def __init__(self, surface):
        self.display_surface = surface
        self.rects = []
        self.locations = []
        self.variance = []
        self.initialise()

    def initialise(self):
        for i in range(30):
            pos_x = random.randint(0, game_screen_width - 100)
            pos_y = random.randint(0, game_screen_height - 50)
            rectangle = pg.Rect(pos_x, pos_y, 6, 6)
            self.rects.append(rectangle)
            self.variance.append(random.randint(20, 50))
            if random.randint(0, 1) == 1:
                self.variance[-1] = -self.variance[-1]
            self.locations.append(0)

    def update(self, x_shift, y_shift):
        for i in range(len(self.rects)):
            self.rects[i].x += x_shift
            self.rects[i].y += y_shift

    def run(self):
        for i in range(len(self.rects)):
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

            if i == 15:
                print(y_move, self.variance[15], self.locations[15])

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
        for i in range(len(self.rects)):
            pg.draw.rect(self.display_surface, (255, 241, 232), self.rects[i])
