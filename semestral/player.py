# pylint: disable=no-member
# pylint: disable=c-extension-no-member
"""
Module that houses the Player class
"""


from math import ceil
import pygame as pg
from support import import_folder
import settings as st


class Player(pg.sprite.Sprite):
    """
    Responsible for handling everything related to the Player character.
    """
    def __init__(self, pos, surface, create_jump_particles):
        super().__init__()
        self.joysticks = [pg.joystick.Joystick(i) for i in range(pg.joystick.get_count())]
        self.import_character_assets()
        self.frame_index = 0
        self.animation_speed = 0.15
        self.image = self.animations_red['idle'][self.frame_index]
        self.rect = self.image.get_rect(topleft=pos)

        # particles
        self.import_run_particles()
        self.run_particle_frame_index = 0
        self.run_particle_animation_speed = 0.15
        self.display_surface = surface
        self.create_jump_particles = create_jump_particles

        # player movement
        self.direction = pg.math.Vector2(0, 0)
        self.speed = 8
        self.gravity = 1
        self.jump_speed = -16
        self.dash_duration = 0
        self.dash_max = 11
        self.dashes_left = 1

        # player status
        self.status = 'idle'
        self.facing_right = True
        self.on_ground = False
        self.on_right = False
        self.on_left = False

        # death related
        self.spawn_x = 0
        self.spawn_y = 0
        self.is_dead = False
        self.move_towards_speed_x = 0
        self.move_towards_speed_y = 0
        self.dead_image = pg.image.load('textures/character_general/ghost.png')

    def import_character_assets(self):
        """
        Imports character skin assets.
        :return: None
        """
        character_path = 'textures/character_red/'
        self.animations_red = {'idle': [], 'run': [], 'jump': [], 'jump_side': [], 'fall': [], 'fall_side': []}

        for animation in self.animations_red:
            full_path = character_path + animation
            self.animations_red[animation] = import_folder(full_path)

        character_path = 'textures/character_blue/'
        self.animations_blue = {'idle': [], 'run': [], 'jump': [], 'jump_side': [], 'fall': [], 'fall_side': []}

        for animation in self.animations_blue:
            full_path = character_path + animation
            self.animations_blue[animation] = import_folder(full_path)

    def import_run_particles(self):
        """
        Imports the running particles for player.
        :return: None
        """
        self.run_particles = import_folder('textures/particles/run')

    def animate(self):
        """
        Handles playing animations and rotation of textures if needed.
        :return: None
        """
        if self.dashes_left == 0:
            animation = self.animations_blue[self.status]
        else:
            animation = self.animations_red[self.status]

        self.frame_index += self.animation_speed
        if self.frame_index >= len(animation):
            self.frame_index = 0

        if self.facing_right:
            self.image = animation[int(self.frame_index)]
        else:
            self.image = pg.transform.flip(animation[int(self.frame_index)], True, False)

    def animate_run_particles(self):
        """
        Handles animation of running particles as well as their flipped version when it's needed.
        :return: None
        """
        if self.status == 'run' and self.on_ground:
            self.run_particle_frame_index += self.run_particle_animation_speed
            if self.run_particle_frame_index >= len(self.run_particles):
                self.run_particle_frame_index = 0

            particle = self.run_particles[int(self.run_particle_frame_index)]
            if self.facing_right:
                pos = self.rect.bottomleft - pg.math.Vector2(0, 12)
                self.display_surface.blit(particle, pos)
            else:
                pos = self.rect.bottomright - pg.math.Vector2(6, 12)
                self.display_surface.blit(pg.transform.flip(particle, True, False), pos)

    def get_ESC_pressed(self):
        """
        Checks if ESC key or button_7 on joystick is being pressed.
        :return: True if yes, otherwise False
        """
        for event in st.events:
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_ESCAPE:
                    return True
            if event.type == pg.JOYBUTTONDOWN:
                if event.button == 7:
                    return True
        return False

    def get_SPACE_pressed(self, keys):
        """
        Checks if SPACE key or button_0 on joystick is being pressed.
        :return: True if yes, otherwise False
        """
        if keys[pg.K_SPACE]:
            return True
        for event in st.events:
            if event.type == pg.JOYBUTTONDOWN:
                if event.button == 0:
                    return True
        return False

    def get_SHIFT_pressed(self, keys):
        """
        Checks if SHIFT key or button_1 on joystick is being pressed.
        :return: True if yes, otherwise False
        """
        if keys[pg.K_LSHIFT]:
            return True
        for event in st.events:
            if event.type == pg.JOYBUTTONDOWN:
                if event.button == 1:
                    return True
        return False

    def get_RIGHT_pressed(self, keys):
        """
        Checks if RIGHT key is being pressed or joystick is on the right.
        :return: True if yes, otherwise False
        """
        if keys[pg.K_RIGHT]:
            return True
        if len(self.joysticks) != 0 and pg.joystick.Joystick(0).get_axis(0) >= 0.5:
            return True
        return False

    def get_LEFT_pressed(self, keys):
        """
        Checks if LEFT key is being pressed or joystick is on the left.
        :return: True if yes, otherwise False
        """
        if keys[pg.K_LEFT]:
            return True
        if len(self.joysticks) != 0 and pg.joystick.Joystick(0).get_axis(0) <= -0.5:
            return True
        return False

    def get_UP_pressed(self, keys):
        """
        Checks if UP key is being pressed or joystick is on the top.
        :return: True if yes, otherwise False
        """
        if keys[pg.K_UP]:
            return True
        if len(self.joysticks) != 0 and pg.joystick.Joystick(0).get_axis(1) <= -0.5:
            return True
        return False

    def get_DOWN_pressed(self, keys):
        """
        Checks if DOWN key is being pressed or joystick is on the bottom.
        :return: True if yes, otherwise False
        """
        if keys[pg.K_DOWN]:
            return True
        if len(self.joysticks) != 0 and pg.joystick.Joystick(0).get_axis(1) >= 0.5:
            return True
        return False

    def get_dash_input(self):
        """
        Reads arrow/joystick after dash has been activated and calculates the direction
        the dash is pointing in.
        :return: None
        """
        keys = pg.key.get_pressed()

        if self.get_UP_pressed(keys):
            if self.get_LEFT_pressed(keys):
                self.direction.x = - 11
                self.direction.y = - 11
            elif self.get_RIGHT_pressed(keys):
                self.direction.x = 11
                self.direction.y = - 11
            else:
                self.direction.x = 0
                self.direction.y = - 14  # as - 2 * speed it gives too much momentum
        elif self.get_DOWN_pressed(keys):
            if self.get_LEFT_pressed(keys):
                self.direction.x = - 11
                self.direction.y = 11
            elif self.get_RIGHT_pressed(keys):
                self.direction.x = 11
                self.direction.y = 11
            else:
                self.direction.x = 0
                self.direction.y = 2 * self.speed
        else:
            self.direction.y = 0
            if self.get_LEFT_pressed(keys):
                self.direction.x = - 2 * self.speed
            else:
                if self.facing_right:
                    self.direction.x = 2 * self.speed
                else:
                    self.direction.x = - 2 * self.speed
                    self.facing_right = False

        self.dash_duration = self.dash_max
        self.dashes_left -= 1

    def get_input(self):
        """
        Reads player input and determines what should happen with the character.
        :return: None
        """
        if not self.is_dead:
            keys = pg.key.get_pressed()
            if self.get_ESC_pressed():
                st.menu_buttons = ['continue', 'exit game']
                st.menu = True
            if self.dash_duration == 0:
                if self.get_RIGHT_pressed(keys):
                    self.direction.x = self.speed
                    self.facing_right = True
                elif self.get_LEFT_pressed(keys):
                    self.direction.x = - self.speed
                    self.facing_right = False
                else:
                    self.direction.x = 0
                if self.get_SPACE_pressed(keys) and self.on_ground:
                    self.jump()
                    self.create_jump_particles(self.rect.midbottom)
                elif self.get_SHIFT_pressed(keys) and self.dashes_left != 0:
                    self.get_dash_input()
            else:
                self.dash_duration -= 1
        else:
            self.dead_move()

    def get_status(self):
        """
        Determines the player status, which is then used in animating the player movement.
        :return: None
        """
        if self.direction.y < 0:
            if self.direction.x != 0:
                self.status = 'jump_side'
            else:
                self.status = 'jump'
        elif self.direction.y > 4:
            if self.direction.x != 0:
                self.status = 'fall_side'
            else:
                self.status = 'fall'
        else:
            if self.direction.x != 0:
                self.status = 'run'
            else:
                self.status = 'idle'

    def die(self):
        """
        Changes attributes that need resetting when the player dies.
        :return: None
        """
        self.is_dead = True
        self.dash_duration = 0
        self.dashes_left = 1
        self.status = 'idle'
        self.facing_right = True
        self.on_ground = False
        self.on_right = False
        self.on_left = False
        self.image = self.dead_image

    def dead_move(self):
        """
        Handles movement of the ghost of the player when the player is dead.
        :return: None
        """
        if self.spawn_x == self.rect.topleft[0] and self.spawn_y == self.rect.topleft[1]:
            self.revive()

        if self.move_towards_speed_x == 0 and self.move_towards_speed_y == 0:
            self.move_towards_speed_x = int(ceil(abs(self.spawn_x - self.rect.topleft[0]) / 20))
            self.move_towards_speed_y = int(ceil(abs(self.spawn_y - self.rect.topleft[1]) / 20))

        if abs(self.spawn_x - self.rect.topleft[0]) < self.move_towards_speed_x:
            self.move_towards_speed_x = abs(self.spawn_x - self.rect.topleft[0])

        if self.spawn_x < self.rect.topleft[0]:
            self.direction.x = - self.move_towards_speed_x
            self.image = pg.transform.flip(self.dead_image, True, False)
        else:
            self.direction.x = self.move_towards_speed_x

        if abs(self.spawn_y - self.rect.topleft[1]) < self.move_towards_speed_y:
            self.move_towards_speed_y = abs(self.spawn_y - self.rect.topleft[1])

        if self.spawn_y < self.rect.topleft[1]:
            self.direction.y = - self.move_towards_speed_y
        else:
            self.direction.y = self.move_towards_speed_y

    def revive(self):
        """
        Resets some needed attributes once the player ghost reached spawn and respawned.
        :return: None
        """
        self.is_dead = False
        self.move_towards_speed_x = 0
        self.move_towards_speed_y = 0
        self.direction.y = 0
        self.frame_index = 0
        self.image = self.animations_red['idle'][self.frame_index]

    def apply_gravity(self):
        """
        Applies a small amount of downward momentum to player's direction to simulate gravity.
        :return: None
        """
        if self.dash_duration == 0:
            self.direction.y += self.gravity

    def jump(self):
        """
        Applies upward momentum to player when the user jumps.
        :return: None
        """
        self.direction.y = self.jump_speed
        self.on_ground = False

    def update(self, spawn_x, spawn_y):
        """
        Main player loop.
        :param spawn_x: x coordinate of the players spawn location
        :param spawn_y: y coordinate of the players spawn location
        :return: None
        """
        self.joysticks = [pg.joystick.Joystick(i) for i in range(pg.joystick.get_count())]
        self.spawn_x = spawn_x
        self.spawn_y = spawn_y
        self.get_input()
        if not self.is_dead:
            self.get_status()
            self.animate()
            self.animate_run_particles()
