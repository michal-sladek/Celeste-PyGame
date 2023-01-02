"""
Module that holds the Level class.
"""

import random
import pygame as pg
from tiles import Tile, SnowTiles, WindTiles
import settings as st
from player import Player
from static_particles import StaticParticleEffect


class Level:
    """
    Responsible for handling everything related to the level that is being played on.
    """

    def __init__(self, level, surface):
        self.display_surface = surface
        self.top_left_corner_x = 0
        self.top_left_corner_y = 0
        self.spawn_x = 0
        self.spawn_y = 0
        self.current_level = level
        self.setup_level()
        self.world_shift_x = 0
        self.world_shift_y = 0
        self.current_x = 0
        self.player_deaths = 0
        self.time = 0
        self.wind_tiles = WindTiles(surface)

        # particles
        self.particle_sprite = pg.sprite.GroupSingle()
        self.player_on_ground = False
        self.snow_tiles = SnowTiles(surface)

    def swap_to_next_level(self):
        """
        Swaps the map to the next level, if there is any, else it prompts the menu to show the end screen.
        :return: None
        """
        self.current_level += 1
        if self.current_level < len(st.level_maps):
            self.setup_level()
        else:
            st.menu = True
            self.save_game(1)
            st.menu_buttons = ['exit game']

    def create_jump_particles(self, pos):
        """
        Creates jump particles and adds them to the list of particles.
        :param pos: midbottom of where the particles should draw
        :return: None
        """
        jump_particle_sprite = StaticParticleEffect(pos, 'jump')
        self.particle_sprite.add(jump_particle_sprite)

    def create_other_particles(self):
        """
        Creates dash or landing particles and adds them to particles.
        :return: None
        """
        if self.player.sprite.dash_duration > 0 and not self.particle_sprite.sprites():
            dash_particle = StaticParticleEffect(self.player.sprite.rect.midbottom, 'dash')
            dash_particle.animation_speed = 0.1
            self.particle_sprite.add(dash_particle)
        if not self.player_on_ground and self.player.sprite.on_ground and not self.particle_sprite.sprites():
            fall_dust_particle = StaticParticleEffect(self.player.sprite.rect.midbottom, 'land')
            self.particle_sprite.add(fall_dust_particle)

    def calculate_level_idx(self):
        """
        Method used for calculating the top left of the game screen in a way that
        the "camera" is not looking outside of the level. This value represents
        the x and y distance from the level 0,0 (top left) to the screens top
        left corner.
        :return: x, y coordinates of the top left corner of the level on screen
        """
        level_map = st.level_maps[self.current_level]

        for row_idx, row in enumerate(level_map):
            for col_idx, col in enumerate(row):
                if col == 'P':
                    x = int(st.game_screen_width / 2) - col_idx * st.tile_size - int(st.tile_size / 2)
                    y = int(st.game_screen_height / 2) - row_idx * st.tile_size - int(st.tile_size / 2)
                    if st.load_save is True:
                        x = st.save_file['top_left_corner_x']
                        y = st.save_file['top_left_corner_y']
                        return int(x), int(y)

                    if st.game_screen_width > len(level_map[0]) * st.tile_size:
                        x = int(st.game_screen_width / 2 - len(level_map[0]) / 2 * st.tile_size)
                    elif - x + st.game_screen_width > len(level_map[0]) * st.tile_size:
                        x = - (len(level_map[0]) * st.tile_size - st.game_screen_width)
                    elif x > 0:
                        x = 0

                    if st.game_screen_height > len(level_map) * st.tile_size:
                        y = int(st.game_screen_height / 2 - len(level_map) / 2 * st.tile_size)
                    elif - y + st.game_screen_height > len(level_map) * st.tile_size:
                        y = - (len(level_map) * st.tile_size - st.game_screen_height)
                    elif y > 0:
                        y = 0

                    return int(x), int(y)
        return 0, 0

    def get_tile_neighbors(self, idx_x, idx_y, block_types):
        """
        Finds if a certain tile has neighboring tiles of block_types types.
        :param idx_x: row index of the tile which neighbors we want to find
        :param idx_y: column index of the tile which neighbors we want to find
        :param block_types: neighboring types of blocks that we are looking for
        :return: dictionary with directions and if they are neighbors of interest or not.
        """
        neighbors = {'left': 0, 'top': 0, 'right': 0, 'bottom': 0}
        level = st.level_maps[self.current_level]

        if idx_x - 1 < 0:
            neighbors['top'] = 1
        elif level[idx_x - 1][idx_y] in block_types:
            neighbors['top'] = 1
        if idx_x + 1 == len(level):
            neighbors['bottom'] = 1
        elif level[idx_x + 1][idx_y] in block_types:
            neighbors['bottom'] = 1
        if idx_y - 1 < 0:
            neighbors['left'] = 1
        elif level[idx_x][idx_y - 1] in block_types:
            neighbors['left'] = 1
        if idx_y + 1 == len(level[0]):
            neighbors['right'] = 1
        elif level[idx_x][idx_y + 1] in block_types:
            neighbors['right'] = 1

        return neighbors

    def setup_level_block_helper1(self, neighbors):
        """
        Helper function to setup_level_block that aims to lower the branch count.
        :param neighbors: neighbors of currently looked at block
        :return: loaded image for this block
        """
        image = pg.Surface
        if neighbors['bottom'] == 1 and neighbors['top'] == 1:
            image = pg.image.load('textures/blocks/2_sided/platform_var_1.png.png').convert_alpha()
        elif neighbors['left'] == 1 and neighbors['right'] == 1:
            image = pg.image.load('textures/blocks/2_sided/platform_var_1.png').convert_alpha()
            image = pg.transform.rotate(image, 180)
        else:
            if random.randint(0, 5) == 4:
                image = pg.image.load('textures/blocks/2_sided/corner_var_2.png').convert_alpha()
            else:
                image = pg.image.load('textures/blocks/2_sided/corner_var_1.png').convert_alpha()
            if neighbors['bottom'] == 1 and neighbors['right'] == 1:
                image = pg.transform.rotate(image, 90)
            elif neighbors['top'] == 1 and neighbors['right'] == 1:
                image = pg.transform.rotate(image, 180)
            elif neighbors['top'] == 1 and neighbors['left'] == 1:
                image = pg.transform.rotate(image, 270)
        return image

    def setup_level_block_helper2(self, neighbors):
        """
        Helper function to setup_level_block that aims to lower the branch count.
        :param neighbors: neighbors of currently looked at block
        :return: loaded image for this block
        """
        image = pg.image.load('textures/blocks/1_sided/var_1.png').convert_alpha()
        if neighbors['right'] == 1 and neighbors['top'] == 1 and neighbors['left'] == 1:
            image = pg.transform.rotate(image, 90)
        elif neighbors['top'] == 1 and neighbors['left'] == 1 and neighbors['bottom'] == 1:
            image = pg.transform.rotate(image, 180)
        elif neighbors['bottom'] == 1 and neighbors['left'] == 1 and neighbors['right'] == 1:
            image = pg.transform.rotate(image, 270)
        return image

    def setup_level_block(self, idx_x, idx_y, x, y):
        """
        Sets up the textures of blocks of the level from the char array.
        :param idx_x: row index of the char
        :param idx_y: column index of the char
        :param x: x coordinate of where this block is on the screen
        :param y: y coordinate of where this block is on the screen
        :return: None
        """
        neighbors = self.get_tile_neighbors(idx_x, idx_y, 'X')
        result = 0
        for i in neighbors.values():
            result += i

        image = pg.Surface
        if result == 0:
            image = pg.image.load('textures/blocks/4_sided/var_1.png').convert_alpha()
        elif result == 1:
            image = pg.image.load('textures/blocks/3_sided/var_1.png').convert_alpha()
            if neighbors['top'] == 1:
                image = pg.transform.rotate(image, 90)
            elif neighbors['left'] == 1:
                image = pg.transform.rotate(image, 180)
            elif neighbors['bottom'] == 1:
                image = pg.transform.rotate(image, 270)
        elif result == 2:
            image = self.setup_level_block_helper1(neighbors)
        elif result == 3:
            image = self.setup_level_block_helper2(neighbors)
        else:
            if random.randint(0, 8) == 7:
                image = pg.image.load('textures/blocks/0_sided/var_2.png').convert_alpha()
            else:
                image = pg.image.load('textures/blocks/0_sided/var_1.png').convert_alpha()
        tile_sprite = Tile(image, (x, y))
        self.tiles.add(tile_sprite)

    def setup_level_background(self, idx_x, idx_y, x, y):
        """
        Sets up the textures of backgrounds of the level from the char array.
        :param idx_x: row index of the char
        :param idx_y: column index of the char
        :param x: x coordinate of where this background is on the screen
        :param y: y coordinate of where this background is on the screen
        :return: None
        """
        neighbors = self.get_tile_neighbors(idx_x, idx_y, ['X', 'B'])
        result = 0
        for i in neighbors.values():
            result += i

        image = pg.Surface
        if result in [0, 3, 4] or (neighbors['left'] == 1 and neighbors['right'] == 1) or (
                neighbors['top'] == 1 and neighbors['bottom'] == 1):
            tmp = random.randint(0, 10)
            if tmp == 4:
                image = pg.image.load('textures/background/full/var_3.png').convert_alpha()
            elif tmp == 3:
                image = pg.image.load('textures/background/full/var_2.png').convert_alpha()
            else:
                image = pg.image.load('textures/background/full/var_1.png').convert_alpha()
        elif result == 1:
            image = pg.image.load('textures/background/corner/var_1.png').convert_alpha()
            if neighbors['top'] == 1:
                image = pg.transform.rotate(image, 180)
            elif neighbors['left'] == 1:
                image = pg.transform.rotate(image, 270)
        else:
            image = pg.image.load('textures/background/corner/var_1.png').convert_alpha()
            if neighbors['top'] == 1 and neighbors['right'] == 1:
                image = pg.transform.rotate(image, 90)
            elif neighbors['top'] == 1 and neighbors['left'] == 1:
                image = pg.transform.rotate(image, 180)
            elif neighbors['left'] == 1 and neighbors['bottom'] == 1:
                image = pg.transform.rotate(image, 270)

        tile_sprite = Tile(image, (x, y))
        self.background_tiles.add(tile_sprite)

    def setup_level_decorations(self, idx_x, idx_y, x, y):
        """
        Sets up the textures of decorations of the level from the char array.
        :param idx_x: row index of the char
        :param idx_y: column index of the char
        :param x: x coordinate of where this decoration is on the screen
        :param y: y coordinate of where this decoration is on the screen
        :return: None
        """
        neighbors = self.get_tile_neighbors(idx_x, idx_y, 'D')
        result = 0
        for i in neighbors.values():
            result += i

        image = pg.Surface
        if result == 0:
            tmp = random.randint(0, 2)
            if tmp == 1:
                image = pg.image.load('textures/decorations/plants/var_1.png').convert_alpha()
            else:
                image = pg.image.load('textures/decorations/plants/var_2.png').convert_alpha()
        elif result == 1:
            if neighbors['bottom'] == 1:
                image = pg.image.load('textures/decorations/tree/top.png').convert_alpha()
            else:
                image = pg.image.load('textures/decorations/tree/bot.png').convert_alpha()

        tile_sprite = Tile(image, (x, y))
        self.decorations.add(tile_sprite)

    def setup_level_spikes(self, orientation, x, y):
        """
        Sets up the textures of spikes of the level from the char array.
        :param orientation: orientation of the spike
        :param x: x coordinate of where this spike is on the screen
        :param y: y coordinate of where this spike is on the screen
        :return: None
        """
        image = pg.image.load('textures/interactables/spike/var_1.png').convert_alpha()
        if orientation == '2':
            image = pg.transform.rotate(image, 90)
        elif orientation == '3':
            image = pg.transform.rotate(image, 180)
        elif orientation == '4':
            image = pg.transform.rotate(image, 270)

        tile_sprite = Tile(image, (x, y))
        self.spikes.add(tile_sprite)

    def setup_level(self):
        """
        Sets up the level and player for rendering from the level file, additionally can
        use info from a save file in conjunction with the level file.
        :return: None
        """
        self.tiles = pg.sprite.Group()
        self.background_tiles = pg.sprite.Group()
        self.decorations = pg.sprite.Group()
        self.spikes = pg.sprite.Group()
        self.player = pg.sprite.GroupSingle()
        self.exit = pg.sprite.GroupSingle()
        if st.load_save is True:
            self.time = st.save_file['time']
            self.player_deaths = st.save_file['player_deaths']
            self.current_level = st.save_file['current_level']
        self.top_left_corner_x, self.top_left_corner_y = self.calculate_level_idx()

        for row_idx, row in enumerate(st.level_maps[self.current_level]):
            for col_idx, col in enumerate(row):
                x = self.top_left_corner_x + col_idx * st.tile_size
                y = self.top_left_corner_y + row_idx * st.tile_size
                if col == 'X':
                    self.setup_level_block(row_idx, col_idx, x, y)
                elif col == 'B':
                    self.setup_level_background(row_idx, col_idx, x, y)
                elif col == 'D':
                    self.setup_level_decorations(row_idx, col_idx, x, y)
                elif col in ['1', '2', '3', '4']:
                    self.setup_level_spikes(col, x, y)
                elif col == 'P':
                    self.spawn_x = x
                    self.spawn_y = y
                    if st.load_save is True:
                        x = st.save_file['player_x']
                        y = st.save_file['player_y']
                    player_sprite = Player((x, y), self.display_surface, self.create_jump_particles)
                    self.player.add(player_sprite)
                elif col == 'E':
                    exit_tile = Tile(pg.Surface((st.tile_size, st.tile_size)), (x, y))
                    self.exit.add(exit_tile)

    def __scroll_x(self):
        """
        Determines if the player is close enough to screen border on the X axis
        in order to trigger the level to scroll.
        :return: None
        """
        player = self.player.sprite
        player_x = player.rect.centerx
        direction_x = player.direction.x

        if player_x < 2 * st.game_screen_width / 5 and direction_x < 0:
            self.world_shift_x = - direction_x
        elif player_x > 3 / 5 * st.game_screen_width and direction_x > 0:
            self.world_shift_x = - direction_x
        else:
            self.world_shift_x = 0

    def __scroll_y(self):
        """
        Determines if the player is close enough to screen border on the Y axis
        in order to trigger the level to scroll
        :return: None
        """
        player = self.player.sprite
        player_y = player.rect.centery
        direction_y = player.direction.y

        if player_y < st.game_screen_height / 3 and direction_y < 0:
            self.world_shift_y = - direction_y
        elif player_y > 2 / 3 * st.game_screen_height and player.direction.y > 0:
            self.world_shift_y = - direction_y
        else:
            self.world_shift_y = 0

    def __update_positions(self, shift_x, shift_y):
        """
        Responsible for updating all world object positions.
        :param shift_x: object shift on X axis
        :param shift_y: object shift on Y axis
        :return: None
        """
        self.tiles.update(shift_x, shift_y)
        self.background_tiles.update(shift_x, shift_y)
        self.decorations.update(shift_x, shift_y)
        self.spikes.update(shift_x, shift_y)
        self.particle_sprite.update(shift_x, shift_y)
        self.wind_tiles.update(shift_x, shift_y)
        self.snow_tiles.update(shift_x, shift_y)

    def horizontal_movement_world_move(self):
        """
        Determines how much the world should move on X axis in a way where the camera will never
        look outside the level borders.
        :return: None
        """
        if st.game_screen_width > len(st.level_maps[self.current_level][0]) * st.tile_size:
            self.world_shift_x = 0
        elif self.world_shift_x < 0:
            if - self.top_left_corner_x + st.game_screen_width - self.world_shift_x > len(
                    st.level_maps[self.current_level][0]) * st.tile_size:
                self.world_shift_x = - self.top_left_corner_x + st.game_screen_width - len(
                    st.level_maps[self.current_level][0]) * st.tile_size
        elif self.world_shift_x > 0:
            if self.top_left_corner_x + self.world_shift_x > 0:
                self.world_shift_x = - self.top_left_corner_x

        self.__update_positions(int(self.world_shift_x), 0)
        self.top_left_corner_x += int(self.world_shift_x)
        self.spawn_x += int(self.world_shift_x)
        self.exit.update(int(self.world_shift_x), 0)

    def horizontal_movement_collision(self):
        """
        Gives collision to player and blocks on the X axis, so left and right.
        This makes it so the player cannot simply walk through objects.
        :return: None
        """
        player = self.player.sprite
        self.horizontal_movement_world_move()
        player.rect.x += player.direction.x + self.world_shift_x

        if not player.is_dead:
            for sprite in self.tiles.sprites():
                if sprite.rect.colliderect(player.rect):
                    if player.direction.x < 0:
                        player.rect.left = sprite.rect.right
                        player.on_left = True
                        self.current_x = player.rect.left
                    elif player.direction.x > 0:
                        player.rect.right = sprite.rect.left
                        player.on_right = True
                        self.current_x = player.rect.right

            if player.on_left and (player.rect.left < self.current_x or player.direction.x >= 0):
                player.on_left = False
            if player.on_right and (player.rect.right > self.current_x or player.direction.x <= 0):
                player.on_right = False

    def vertical_movement_world_move(self):
        """
        Determines how much the world should move on Y axis in a way where the camera will never
        look outside the level borders.
        :return: None
        """
        if st.game_screen_height > len(st.level_maps[self.current_level]) * st.tile_size:
            self.world_shift_y = 0
        elif self.world_shift_y < 0:
            if - self.top_left_corner_y + st.game_screen_height - self.world_shift_y > len(
                    st.level_maps[self.current_level]) * st.tile_size:
                self.world_shift_y = - self.top_left_corner_y + st.game_screen_height - len(
                    st.level_maps[self.current_level]) * st.tile_size
        elif self.world_shift_y > 0:
            if self.top_left_corner_y + self.world_shift_y > 0:
                self.world_shift_y = - self.top_left_corner_y

        self.__update_positions(0, int(self.world_shift_y))
        self.top_left_corner_y += int(self.world_shift_y)
        self.spawn_y += int(self.world_shift_y)
        self.exit.update(0, int(self.world_shift_y))

    def vertical_movement_collision(self):
        """
        Gives collision to player and blocks on the Y axis, so left and right.
        This makes it so the player cannot simply fall through objects.
        :return: None
        """
        if self.player.sprite.on_ground:
            self.player_on_ground = True
        else:
            self.player_on_ground = False

        player = self.player.sprite
        if not player.is_dead:
            player.apply_gravity()
        self.vertical_movement_world_move()
        player.rect.y += player.direction.y + self.world_shift_y

        if not player.is_dead:
            for sprite in self.tiles.sprites():
                if sprite.rect.colliderect(player.rect):
                    if player.direction.y < 0:
                        player.rect.top = sprite.rect.bottom
                        player.direction.y = 0
                    elif player.direction.y > 0:
                        player.rect.bottom = sprite.rect.top
                        player.direction.y = 0
                        player.on_ground = True
                        player.dashes_left = 1

        if player.on_ground and player.direction.y < 0 or player.direction.y > 1:
            player.on_ground = False

    def check_player_death(self):
        """
        Checks for player being out of the level or hitting spikes, in which case the player dies.
        :return: None
        """
        player = self.player.sprite
        if not player.is_dead and \
                (player.rect.midright[0] < 0 or player.rect.midleft[0] > st.game_screen_width or
                 player.rect.midbottom[1] < 0 or player.rect.midtop[1] > st.game_screen_height):
            player.die()
            self.player_deaths += 1

        if not player.is_dead:
            for sprite in self.spikes.sprites():
                if sprite.rect.colliderect(player.rect) and not player.is_dead:
                    player.die()
                    self.player_deaths += 1

    def check_player_in_exit(self):
        """
        Checks if player has reached the exit.
        :return: None
        """
        if self.exit.sprite.rect.colliderect(self.player.sprite.rect):
            self.swap_to_next_level()

    def save_game(self, empty):
        """
        Saves crucial game information into the save file.
        :param empty: 0 if the save file isn't supposed to be read and is empty (when no game has
        been played yet, or if last game has finished the game and there is no save file to be loaded.
        1 otherwise.
        :return: None
        """
        strn = 'current_level=' + str(self.current_level) + '\n'
        strn += 'player_deaths=' + str(self.player_deaths) + '\n'
        strn += 'time=' + str(self.time) + '\n'
        strn += 'player_x=' + str(self.player.sprite.rect.topleft[0]) + '\n'
        strn += 'player_y=' + str(self.player.sprite.rect.topleft[1]) + '\n'
        strn += 'top_left_corner_x=' + str(self.top_left_corner_x) + '\n'
        strn += 'top_left_corner_y=' + str(self.top_left_corner_y) + '\n'
        strn += 'empty=' + str(empty)

        with open('save/save_file.txt', "w", encoding="utf-8") as f:
            f.write(strn)

    def run(self):
        """
        main level loop that calculates all needed information and then draws out the individual
        parts on the screen.
        :return: None
        """
        if st.load_save is True:
            self.setup_level()
            st.load_save = False
        self.wind_tiles.run()
        self.snow_tiles.run()
        self.player.update(self.spawn_x, self.spawn_y)  # move player by x and y on X and Y axis
        self.__scroll_x()  # determines if player is on the border and moves the whole level instead of the player
        self.__scroll_y()  # determines if player is on the border and moves the whole level instead of the player
        self.horizontal_movement_collision()  # moves player on X axis and detects collision
        self.vertical_movement_collision()  # moves player on Y axis and detects collision
        self.check_player_in_exit()
        self.create_other_particles()
        self.check_player_death()

        self.wind_tiles.draw()  # draw background wind
        self.tiles.draw(self.display_surface)  # draw level
        self.background_tiles.draw(self.display_surface)  # draw backgrounds
        self.decorations.draw(self.display_surface)  # draw decorations
        self.spikes.draw(self.display_surface)  # draw spikes
        self.player.draw(self.display_surface)  # draw player
        self.particle_sprite.draw(self.display_surface)  # draw particles
        self.snow_tiles.draw()  # draw foreground snow particles

        self.time += 1

        if self.time % 20 == 0:
            self.save_game(0)
