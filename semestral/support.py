from os import walk, scandir
import pygame as pg
import settings as st


def import_folder(path):
    surface_list = []

    for dir_path, dirs, img_files in walk(path):
        for image in img_files:
            full_path = path + '/' + image
            image_surface = pg.image.load(full_path).convert_alpha()
            surface_list.append(image_surface)

    return surface_list

def import_levels():
    count = 0
    for path in scandir('levels'):
        if path.is_file():
            count += 1

    for i in range(count):
        with open('levels/level' + str(i + 1) + '.txt') as f:
            lines = [line.rstrip('\n') for line in f]
            st.level_maps.append(lines)
