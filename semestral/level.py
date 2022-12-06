import pygame as pg

from tiles import Tile
from settings import *
from player import Player


class Level():
    def __init__(self, level_data, surface):
        self.display_surface = surface
        self.setup_level(level_data)
        self.world_shift_x = 0
        self.world_shift_y = 0
        self.foreground = pg.image.load('Textures/foreground.png')


    def setup_level(self, layout):
        self.tiles = pg.sprite.Group()
        self.player = pg.sprite.GroupSingle()

        for row_idx, row in enumerate(layout):
            for col_idx, col in enumerate(row):
                x = col_idx * tile_size
                y = row_idx * tile_size
                if col == 'X':
                    tile_sprite = Tile((x, y), tile_size)
                    self.tiles.add(tile_sprite)
                if col == 'P':
                    player_sprite = Player((x, y))
                    self.player.add(player_sprite)

    def scroll_x(self):
        player = self.player.sprite
        player_x = player.rect.centerx
        direction_x = player.direction.x

        if player_x < screen_width / 4 and direction_x < 0:
            self.world_shift_x = - direction_x
        elif player_x > 3 / 4 * screen_width and direction_x > 0:
            self.world_shift_x = - direction_x
        else:
            self.world_shift_x = 0

    def scroll_y(self):
        player = self.player.sprite
        player_y = player.rect.centery
        direction_y = player.direction.y

        if player_y < screen_height / 4 and direction_y < 0:
            self.world_shift_y = - direction_y
        elif player_y > 3 / 4 * screen_height and player.direction.y > 0:
            self.world_shift_y = - direction_y
        else:
            self.world_shift_y = 0

    def horizontal_movement_collision(self):
        player = self.player.sprite
        player.rect.x += player.direction.x + self.world_shift_x
        self.tiles.update(self.world_shift_x, 0)

        for sprite in self.tiles.sprites():
            if sprite.rect.colliderect(player.rect):
                if player.direction.x < 0:
                    player.rect.left = sprite.rect.right
                elif player.direction.x > 0:
                    player.rect.right = sprite.rect.left

    def vertical_movement_collision(self):
        player = self.player.sprite
        player.apply_gravity()
        player.rect.y += player.direction.y + self.world_shift_y
        self.tiles.update(0, self.world_shift_y)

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

    def run(self):
        self.player.update()  # takes keyboard input and updates player.direction.x and player.direction.y (on jump)
        self.scroll_x()  # determines if player is on the border and moves the whole level instead of the player
        self.scroll_y()  # determines if player is on the border and moves the whole level instead of the player
        self.horizontal_movement_collision()  # moves player on X axis and detects collision
        self.vertical_movement_collision()  # moves player on Y axis and detects collision

        self.tiles.draw(self.display_surface)  # draw level
        self.player.draw(self.display_surface)  # draw player
        self.display_surface.blit(self.foreground, (0, 0))

