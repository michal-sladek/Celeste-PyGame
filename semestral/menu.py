from tiles import Tile
import pygame as pg
import settings as st


class Menu():
    def __init__(self, surface):
        self.display_surface = surface
        self.get_sprites()
        self.highlighted_index = 0

    def get_sprites(self):
        self.buttons = {}
        types = ['new game', 'load game', 'continue', 'exit game', 'logo', 'press enter']

        for i in types:
            self.buttons[i] = pg.image.load('textures/text/' + i + '.png').convert_alpha()

    def get_button_functionality(self, button):
        if button == 'continue':
            self.highlighted_index = 0
            st.menu = False
        elif button == 'exit game':
            pg.event.post(pg.event.Event(pg.QUIT))
        elif button == 'press enter':
            st.menu_buttons = ['new game', 'load game']
        elif button == 'new game':
            #TODO
            self.highlighted_index = 0
            st.menu = False
        elif button == 'load game':
            #TODO
            self.highlighted_index = 0
            st.menu = False

    def get_input(self):
        for event in st.events:
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_ESCAPE:
                    self.highlighted_index = 0
                    st.menu = False
                elif event.key == pg.K_RETURN:
                    self.get_button_functionality(st.menu_buttons[self.highlighted_index])
                elif event.key == pg.K_UP:
                    if self.highlighted_index != 0:
                        self.highlighted_index -= 1
                    else:
                        self.highlighted_index = len(st.menu_buttons) - 1
                elif event.key == pg.K_DOWN:
                    if self.highlighted_index != len(st.menu_buttons) - 1:
                        self.highlighted_index += 1
                    else:
                        self.highlighted_index = 0

    def render(self):
        logo_x = st.game_screen_width/2 - self.buttons['logo'].get_width()/2
        logo_sprite = Tile(self.buttons['logo'], (logo_x, logo_x/2))
        logo_group = pg.sprite.GroupSingle()
        logo_group.add(logo_sprite)
        logo_group.draw(self.display_surface)

        for i in range(len(st.menu_buttons)):
            button_x = st.game_screen_width/2 - self.buttons[st.menu_buttons[i]].get_width()/2
            button_y = logo_x + self.buttons['logo'].get_height()
            button_y += i * (self.buttons[st.menu_buttons[i]].get_height() + 50)
            if i == self.highlighted_index:
                size_x = self.buttons[st.menu_buttons[i]].get_width() + 20
                size_y = self.buttons[st.menu_buttons[i]].get_height() + 20
                rectangle = pg.Rect(button_x-10, button_y-10, size_x, size_y)
                pg.draw.rect(self.display_surface, 'red', rectangle, 5)
            button_sprite = Tile(self.buttons[st.menu_buttons[i]], (button_x, button_y))
            button_group = pg.sprite.GroupSingle()
            button_group.add(button_sprite)
            button_group.draw(self.display_surface)

    def run(self):
        self.get_input()
        self.render()
