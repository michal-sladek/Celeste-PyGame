# pylint: disable=no-member
"""
Module that houses the Menu class
"""


from math import trunc
import pygame as pg
from tiles import Tile
import settings as st


class Menu:
    """
    Responsible for handing the games menus.
    """
    def __init__(self, surface):
        self.display_surface = surface
        self.get_sprites()
        self.highlighted_index = 0
        self.menu_move_cooldown = 0
        self.joysticks = [pg.joystick.Joystick(i) for i in range(pg.joystick.get_count())]

    def get_sprites(self):
        """
        Imports sprites for all menu related items from the textures folder.
        :return: None
        """
        self.buttons = {}
        self.numbers = {}
        self.other = {}

        types_buttons = ['new game', 'load game', 'load game unavailable', 'continue', 'exit game', 'logo', 'press enter', 'deaths', 'time']
        for i in types_buttons:
            self.buttons[i] = pg.image.load('textures/text/' + i + '.png').convert_alpha()

        types_numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
        for i in types_numbers:
            self.numbers[i] = pg.image.load('textures/numbers/' + i + '.png').convert_alpha()

        types_other = ['point', 'colon']
        for i in types_other:
            self.other[i] = pg.image.load('textures/other/' + i + '.png').convert_alpha()

    def get_button_functionality(self, button):
        """
        Determines what happens when a button is pressed.
        :param button: button that has been activated
        :return: None
        """
        if button == 'continue':
            st.menu = False
        elif button == 'exit game':
            pg.event.post(pg.event.Event(pg.QUIT))
        elif button == 'press enter':
            st.menu_buttons = ['new game']
            if st.save_file['empty'] == 1:
                st.menu_buttons.append('load game unavailable')
            else:
                st.menu_buttons.append('load game')
            st.menu_buttons.append('exit game')

        elif button == 'new game':
            st.load_save = False
            st.menu = False
        elif button == 'load game':
            st.load_save = True
            st.menu = False

    def get_UP_event(self):
        """
        Returns if a UP arrow key or UP joystick event happened.
        :return: True if an event happened, otherwise False
        """
        for event in st.events:
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_UP:
                    return True
            if event.type == pg.JOYAXISMOTION:
                if event.axis == 1 and event.value <= -0.5:
                    return True
        return False

    def get_DOWN_event(self):
        """
        Returns if a DOWN arrow key or DOWN joystick event happened.
        :return: True if an event happened, otherwise False
        """
        for event in st.events:
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_DOWN:
                    return True
            if event.type == pg.JOYAXISMOTION:
                if event.axis == 1 and event.value >= 0.5:
                    return True
        return False

    def get_ESC_event(self):
        """
        Returns if an ESC key press or button_7 joystick event happened.
        :return: True if an event happened, otherwise False
        """
        for event in st.events:
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_ESCAPE:
                    return True
            if event.type == pg.JOYBUTTONDOWN:
                if event.button == 7:
                    return True
        return False

    def get_ENTER_event(self):
        """
        Returns if an ENTER key or button_1 joystick event happened.
        :return: True if an event happened, otherwise False
        """
        for event in st.events:
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_RETURN:
                    return True
            if event.type == pg.JOYBUTTONDOWN:
                if event.button == 0:
                    return True
        return False

    def get_input(self):
        """
        Gets input from user and uses it to navigate the menu.
        :return: None
        """
        if self.get_ESC_event():
            st.menu = False
        elif self.get_ENTER_event():
            self.get_button_functionality(st.menu_buttons[self.highlighted_index])
        elif self.get_UP_event() and self.menu_move_cooldown == 0:
            self.menu_move_cooldown = 12
            if self.highlighted_index != 0:
                self.highlighted_index -= 1
            else:
                self.highlighted_index = len(st.menu_buttons) - 1
        elif self.get_DOWN_event() and self.menu_move_cooldown == 0:
            self.menu_move_cooldown = 12
            if self.highlighted_index != len(st.menu_buttons) - 1:
                self.highlighted_index += 1
            else:
                self.highlighted_index = 0

    def render_number(self, xy, sprites, number):
        """
        Renders a number in xy coordinates on the screen.
        :param xy: coordinates where the number should render
        :param sprites: object holding all the number sprites that renders them all at once
        :param number: number to be rendered
        :return: xy coordinates just after the rendered number
        """
        str_number = str(number)
        for i in str_number:
            if i == '.':
                num = Tile(self.other['point'], xy)
                xy = (xy[0] + self.other['point'].get_width() + 6, xy[1])
            else:
                num = Tile(self.numbers[i], xy)
                xy = (xy[0] + self.numbers[i].get_width() + 6, xy[1])
            sprites.add(num)

        return xy

    def turn_numtime_into_dict(self, number):
        """
        Turns the single time value into a dictionary with hours, minutes and seconds.
        :param number: number to be converted
        :return: dictionary of the time
        """
        number = number / 60  # 60 fps -> we get seconds
        result = {}

        result['H'] = str(int(trunc(number / 3600)))
        number = number % 3600
        result['M'] = str(int(trunc(number / 60)))
        number = number % 60
        result['S'] = str(round(number, 2))

        return result

    def render_time(self, xy, sprites, number):
        """
        Renders the game time on the screen.
        :param xy: coordinates of where it should render
        :param sprites: group of sprites that will all get rendered at the same time later
        :param number: number to be rendered
        :return: None
        """
        time = self.turn_numtime_into_dict(number)

        if int(time['H']) > 0 and int(time['M']) < 10:
            time['M'] = '0' + time['M']
        if int(time['M']) > 0 and int(trunc(float(time['S']))) < 10:
            time['S'] = '0' + time['S']
        if len(time['S']) == 3:
            time['S'] = time['S'] + '00'
        if len(time['S']) == 4:
            time['S'] = time['S'] + '0'

        for i in ['H', 'M', 'S']:
            if int(trunc(float(time[i]))) != 0:
                xy = self.render_number(xy, sprites, time[i])
                if i != 'S':
                    colon = Tile(self.other['colon'], xy)
                    sprites.add(colon)
                    xy = (xy[0] + 6 + self.other['colon'].get_width(), xy[1])

    def render_info(self, level):
        """
        renders info about current save file in the bottom left side of the menu.
        :param level: level that holds time and deaths information
        :return: None
        """
        sprites = pg.sprite.Group()

        deaths_xy = (50, st.game_screen_height - 100 - 2 * self.buttons['deaths'].get_height())
        deaths = Tile(self.buttons['deaths'], deaths_xy)
        sprites.add(deaths)
        deaths_xy = (deaths_xy[0] + self.buttons['deaths'].get_width() + 6 * 5, deaths_xy[1])
        self.render_number(deaths_xy, sprites, level.player_deaths)

        time_xy = (50, st.game_screen_height - 50 - self.buttons['time'].get_height())
        time = Tile(self.buttons['time'], time_xy)
        sprites.add(time)
        time_xy = (time_xy[0] + self.buttons['time'].get_width() + 6 * 5, time_xy[1])
        self.render_time(time_xy, sprites, level.time)

        sprites.draw(self.display_surface)

    def render(self, level):
        """
        Renders the menu and it's buttons.
        :param level: level that holds time and deaths information
        :return: None
        """
        logo_x = st.game_screen_width/2 - self.buttons['logo'].get_width()/2
        logo_sprite = Tile(self.buttons['logo'], (logo_x, logo_x/2))
        logo_group = pg.sprite.GroupSingle()
        logo_group.add(logo_sprite)
        logo_group.draw(self.display_surface)

        for i, _ in enumerate(st.menu_buttons):
            button_x = st.game_screen_width/2 - self.buttons[st.menu_buttons[i]].get_width()/2
            button_y = logo_x + self.buttons['logo'].get_height()
            button_y += i * (self.buttons[st.menu_buttons[i]].get_height() + 50)
            if i == self.highlighted_index:
                size_y = self.buttons[st.menu_buttons[i]].get_height() + 20
                rectangle = pg.Rect(200, button_y-10, st.game_screen_width-400, size_y)
                pg.draw.rect(self.display_surface, 'red', rectangle, 5)
            button_sprite = Tile(self.buttons[st.menu_buttons[i]], (button_x, button_y))
            button_group = pg.sprite.GroupSingle()
            button_group.add(button_sprite)
            button_group.draw(self.display_surface)

        if 'exit game' in st.menu_buttons and ('continue' in st.menu_buttons or len(st.menu_buttons) == 1):
            self.render_info(level)

    def run(self, level):
        """
        Main menu loop.
        :param level: level that holds time and deaths information
        :return: None
        """
        self.get_input()
        self.render(level)

        if st.menu is False:
            self.highlighted_index = 0
        if self.menu_move_cooldown != 0:
            self.menu_move_cooldown -= 1
