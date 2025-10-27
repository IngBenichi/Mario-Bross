"""
Configuración y constantes del juego Super Mario Bros
"""

# Configuración de pantalla
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
TITLE = "Super Mario Bros - PyGame Edition"

# Configuración de física
GRAVITY = 0.8
MAX_FALL_SPEED = 15
FRICTION = 0.85

# Configuración del jugador
PLAYER_SPEED = 5
PLAYER_SPRINT_SPEED = 7
PLAYER_JUMP_POWER = -16
PLAYER_BIG_JUMP_POWER = -18
PLAYER_ACCELERATION = 0.5
PLAYER_MAX_LIVES = 3
PLAYER_INVINCIBILITY_TIME = 120  # frames

# Configuración de enemigos
GOOMBA_SPEED = 1.5
KOOPA_SPEED = 2
PIRANHA_SPEED = 1
BULLET_BILL_SPEED = 6

# Configuración de items
MUSHROOM_SPEED = 2
STAR_SPEED = 3
COIN_VALUE = 100
MUSHROOM_VALUE = 1000
FLOWER_VALUE = 1000
STAR_VALUE = 1000
ENEMY_STOMP_VALUE = 100

# Configuración de tiempo
LEVEL_TIME = 300  # segundos

# Colores (R, G, B)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 100, 255)
DARK_BLUE = (0, 0, 139)
YELLOW = (255, 215, 0)
ORANGE = (255, 140, 0)
BROWN = (139, 69, 19)
DARK_BROWN = (101, 67, 33)
SKY_BLUE = (92, 148, 252)
LIGHT_BLUE = (135, 206, 235)
DARK_GREEN = (0, 100, 0)
LIGHT_GREEN = (144, 238, 144)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)
PINK = (255, 192, 203)
PURPLE = (128, 0, 128)
GOLD = (255, 215, 0)
SILVER = (192, 192, 192)

# Colores específicos de Mario
MARIO_RED = (228, 0, 88)
MARIO_BLUE = (0, 88, 248)
MARIO_SKIN = (255, 220, 177)
MARIO_BROWN = (136, 64, 0)
MARIO_YELLOW = (248, 216, 56)

# Colores de bloques
BRICK_COLOR = (168, 74, 0)
BRICK_DARK = (136, 52, 0)
QUESTION_COLOR = (248, 148, 0)
GROUND_COLOR = (168, 74, 0)
PIPE_GREEN = (0, 168, 0)
PIPE_DARK_GREEN = (0, 120, 0)

# Estados del jugador
STATE_SMALL = "small"
STATE_BIG = "big"
STATE_FIRE = "fire"
STATE_STAR = "star"

# Direcciones
LEFT = -1
RIGHT = 1

# Tipos de bloques
BLOCK_BRICK = "brick"
BLOCK_QUESTION = "question"
BLOCK_GROUND = "ground"
BLOCK_PIPE = "pipe"
BLOCK_INVISIBLE = "invisible"

# Tipos de enemigos
ENEMY_GOOMBA = "goomba"
ENEMY_KOOPA = "koopa"
ENEMY_PIRANHA = "piranha"
ENEMY_BULLET_BILL = "bullet_bill"

# Tipos de items
ITEM_MUSHROOM = "mushroom"
ITEM_FIRE_FLOWER = "fire_flower"
ITEM_STAR = "star"
ITEM_COIN = "coin"
ITEM_1UP = "1up"

# Partículas
PARTICLE_COIN = "coin_particle"
PARTICLE_BRICK = "brick_particle"
PARTICLE_SCORE = "score_particle"
PARTICLE_FIREBALL = "fireball"

# Niveles
WORLD_1_1 = "1-1"
WORLD_1_2 = "1-2"
WORLD_1_3 = "1-3"
