import pygame;

# Init
pygame.display.init()
INFO = pygame.display.Info()
FPS = 60.0

# Colors
WHITE_COLOR = (255, 255, 255)
BLACK_COLOR = (0, 0, 0)
BLACK_ALPHA_COLOR = (0, 0, 0, 0)
BLUE_COLOR = (51, 51, 255)
BACKGROUND_COLOR = (219, 219, 219)
BUTTON_BACKGROUND_COLOR = (180, 180, 180)
BUTTON_HOVER_BACKGROUND_COLOR = (140, 140, 140)
BUTTON_FONT_COLOR = (0, 0, 0)
BUTTON_HOVER_FONT_COLOR = (255, 255, 255)
BUTTON_BORDER_COLOR = (0, 0, 0)
BUTTON_HOVER_BORDER_COLOR = (255, 255, 255)
BUTTON_SELECTED_BORDER_COLOR = (255, 0, 0)

# Size
SIZE = 36; # int(INFO.current_h * 0.035)
SCALE = 0.75
WINDOW_HEIGHT = 17 * SIZE
WINDOW_WIDTH = 17 * SIZE
WINDOW_SIZE = (WINDOW_WIDTH, WINDOW_HEIGHT)

# Button
TEXT_BUTTON_WIDTH = 150
TEXT_BUTTON_HEIGHT = 50

# Asset names
#   terrain images
TERRAIN_URL = "./src/img/terrain/"
WALL_NAME = "wall.png"
BOX_NAME = "box.png"
ROAD_NAME = "road.png"

# Player settings
PLAYER_ONE_DEFAULT_X_POSITION = 1
PLAYER_ONE_DEFAULT_Y_POSITION = 1
PLAYER_ONE_DEFAULT_DIRECTION = 2 # clockwise, like 0 = up, 1 = right....

# I don't know what these are, and if these should be here
# If they are needed here, then modify the players_init function in game.py
# If not, then the player class's constructor needs to be modified
PLAYER_ONE_DEFAULT_FRAME = 0
PLAYER_ONE_DEFAULT_ANIMATION = None

PLAYER_TWO_DEFAULT_X_POSITION = 15
PLAYER_TWO_DEFAULT_Y_POSITION = 13
PLAYER_TWO_DEFAULT_DIRECTION = 0 # clockwise, like 0 = up, 1 = right....

PLAYER_THREE_DEFAULT_X_POSITION = 15
PLAYER_THREE_DEFAULT_Y_POSITION = 1
PLAYER_THREE_DEFAULT_DIRECTION = 3 # clockwise, like 0 = up, 1 = right....

PLAYER_DEFAULT_BOMB_LIMIT = 1
PLAYER_DEFAULT_POWER_UP_LIST = []
PLAYER_DEFAULT_SPEED = 10

MAX_SAVE_GAME = 5

# Enemy settings
ENEMY_COUNT = 4
ENEMY_DISTANCE_FROM_PLAYER = 4 # when initializing enemies, the enemies will be at least this far from players

# Map setting 
MAP_WIDTH =  17
MAP_HEIGHT = 15

# Block settings
WALL = 1
BOX = 2
ROAD = 3

# Bomb settings
BOMB_TIME_TO_EXPLODE = 3 # seconds
BOMB_SECONDS_TO_PHASE_TWO = 1 # seconds
BOMB_SECONDS_TO_PHASE_THREE = 2 # seconds
BOMB_DEFAULT_RANGE = 2

# Explosion settings
EXPLOSION_SPREAD_INTERVAL = 0.1 # seconds
EXPLOSION_TIME_AFTER_RANGE_REACHED = 1 # seconds

#Power up settings
DROP_RATE = 0.3