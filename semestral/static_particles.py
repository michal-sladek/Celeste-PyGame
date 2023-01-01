"""
Module that holds the StaticParticleEffect class.
"""


import pygame as pg
from support import import_folder


class StaticParticleEffect(pg.sprite.Sprite):
    """
    Handles everything related to the playing of static animations.
    """
    def __init__(self, pos, anim_type):
        super().__init__()
        self.frame_index = 0
        self.animation_speed = 0.2
        self.frames = import_folder('textures/particles/'+anim_type)
        self.image = self.frames[self.frame_index]
        self.rect = self.image.get_rect(midbottom=pos)

    def animate(self):
        """
        Iterates the indexes of the animation and chooses the needed image.
        :return: None
        """
        self.frame_index += self.animation_speed
        if self.frame_index >= len(self.frames):
            self.kill()
        else:
            self.image = self.frames[int(self.frame_index)]

    def update(self, x_shift, y_shift):
        """
        Updates the x and y coordinates of the animation and iterates the animation.
        :param x_shift: how much should the animation shift on X axis
        :param y_shift: how much should the animation shift on Y axis
        :return: None
        """
        self.animate()
        self.rect.x += x_shift
        self.rect.y += y_shift
