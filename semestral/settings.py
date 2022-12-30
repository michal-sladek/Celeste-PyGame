tile_size = 48
screen_width = 1920
game_screen_width = 852
screen_height = 1080
game_screen_height = 804

def init_levels():
    global level_maps
    level_maps = []

def init_menu_global():
    global menu
    menu = True
    global menu_buttons
    menu_buttons = ['press enter']
    global events
    events = []
    global load_save
    load_save = False
    global save_file
    save_file = {}
    global save_exists
    save_exists = False
