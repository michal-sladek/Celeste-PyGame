"""
Holds some support functions that other classes use.
"""
import os
from os import walk, scandir
import pygame as pg
import settings as st


def import_folder(path):
    """
    imports all images from a given file.
    :param path: path to file from which images should be imported
    :return: a list of pg.Surface objects
    """
    surface_list = []

    for _, __, img_files in walk(path):
        for image in img_files:
            full_path = path + '/' + image
            image_surface = pg.image.load(full_path).convert_alpha()
            surface_list.append(image_surface)

    return surface_list


def import_levels(path):
    """
    Imports all levels from levels folder and puts them into the global st.level_maps list
    :return: None
    """
    count = 0
    for j in scandir(path):
        if j.is_file():
            count += 1

    for i in range(count):
        with open(path + r'/level' + str(i + 1) + '.txt', encoding="utf-8") as f:
            lines = [line.rstrip('\n') for line in f]
            st.level_maps.append(lines)


def import_save_file():
    """
    Imports the save file from save folder and saves the information into global st.save_file variable
    :return: None
    """
    with open('save/save_file.txt', encoding="utf-8") as f:
        lines = f.readlines()
        for line in lines:
            line = line.strip()
            st.save_file[line[:line.find('=')]] = int(float(line[(line.find('=')+1):]))


def check_needed_files():
    """
    Checks if all necessary files are present.
    :return: List of missing files.
    """
    missing = []
    required_main_folders = ['save', 'levels', 'textures']
    for i in required_main_folders:
        if i not in os.listdir('.'):
            missing.append(f"missing folder: {i}")
    if 'save' not in missing and 'save_file.txt' not in os.listdir('./save'):
        missing.append("missing save/save_file.txt")
    if 'levels' not in missing and 'level1.txt' not in os.listdir('./levels'):
        missing.append("missing first level: levels/level1.txt")

    if 'textures' not in missing:
        count = 0
        for _, __, files in os.walk('./textures'):
            count += len(files)
        if count != 85:
            missing.append(f"missing {85 - count} texture files from the ./textures folder")

    if len(missing) != 0:
        missing.append("to reacquire missing files please reinstall the game")

    return missing
