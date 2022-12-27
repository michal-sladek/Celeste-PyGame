from support import import_folder

level_maps = [[
    'XXXXXXXXXXXXXXXXXXXXXXXXXXXXX',
    'XXXXXXX4            3XXXXXXXX',
    'XXX4       XXXX    DBBB  XXXX',
    'XXX4    2XXXXXB   XXXB     XX',
    'XX       BBBBBBBBBXXX       X',
    'E     XXXBB BB  BBXX  D   XXX',
    'XX D    XX     1111 D XXXXXXX',
    'XXXXXX11XX11111XXXX D   BBBXX',
    'XXXXXXXXXXXXXXXXXXXXXXXX  BXX',
    'XXXXB DXXXXXX   D     BB   2X',
    'XX  BBXXXXXXB  XXXXX11 XXX 2X',
    'B D  BXXXXXXB D  XXXXX11111XX',
    'BBXXXXXBBBXXXXD      XXXXXXXX',
    'XXXX    BB XXXX    DBBBBBXXXX',
    'XXBB     BB33X311XXXXXXBBBXXX',
    'X4B       BBBBBXXXBBB BBBXXXX',
    'XXB       BBB   BB   BXXXXXXX',
    'XXX11    BBD     BB      2XXX',
    'XXXXX1D BBPD    D BB111  XXXX',
    'XXXXXXX XXXXX  XXXXXXXX  XXXX'],
   ['    E             ',
    '  XXXXX           ',
    '           XXXX   ',
    '                  ',
    '  XX              ',
    '      XXX        X',
    'X                X',
    'XXXXXX  XX     XXX',
    '                  ',
    '               XX ',
    'XX    xx        XX',
    '                  ',
    '  XX              ',
    '      XXX   P    X',
    'X        XXXXXXXXX'],
    ['                            X',
     '  XXXXX              XX      ',
     '           XXXX              ',
     '   P               XX        ',
     '  XX               XX       X',
     '      XXX        XX        X ',
     'X                XX   XXXXXXX',
     'XXXXXX  XX     XXXX          ',
     '                             ',
     '               XX      XXXXXX',
     'XXXXXX  XXX   XXXXXXX       X',
     'XXXXXX  XX     XXXX          ',
     '         XXX              XXX',
     '               XX          EX',
     'XXXXXXXXXXXXXXXXXXXXX   XXXXX']]

tile_size = 48
screen_width = 1920
game_screen_width = 852
screen_height = 1080
game_screen_height = 804

def init_menu_global():
    global menu
    menu = True
    global menu_buttons
    menu_buttons = ['press enter']
    global events
    events = []
