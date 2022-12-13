from os import walk
import pygame as pg
from settings import *


def import_folder(path):
    surface_list = []

    for dir_path, dirs, img_files in walk(path):
        for image in img_files:
            full_path = path + '/' + image
            image_surface = pg.image.load(full_path).convert_alpha()
            surface_list.append(image_surface)

    return surface_list


