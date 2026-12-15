import importlib
try:
    pygame = importlib.import_module("pygame")
except ModuleNotFoundError as error:
    if error.name != "pygame":
        raise
    raise SystemExit("pygame is required. Install it with: python -m pip install pygame") from error
import sys
import random
import math
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SPRITE_DIR = BASE_DIR / "Sprites"
SOUND_DIR = BASE_DIR / "Sounds"
ICON_DIR = BASE_DIR / "Game icons" / "PNG" / "Default (64px)"

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 560
FPS = 60
TILE_WIDTH = 40
TILE_HEIGHT = 40

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 214, 70)
ORANGE = (255, 150, 60)
RED = (255, 90, 100)
GREEN = (120, 235, 140)
CYAN = (110, 225, 255)
PINK = (255, 130, 200)
INK = (24, 16, 38)

GAME_TITLE = "PARCEL PANIC"
ROUTE_NAME = "7-B"
LEVEL_TIME = 360
START_LIVES = 3
MAX_HEARTS = 5
START_HEARTS = 3

ZONES = [
    {"name": "PURPLE GULCH", "start": 0, "theme": "purple", "sky": ((52, 20, 104), (238, 112, 150)), "far": (126, 72, 168), "near": (84, 42, 128), "cloud": (255, 170, 205), "stars": True, "ice": False, "snow": False, "embers": False, "accent": (200, 120, 255)},
    {"name": "DESERT DUMPSTER", "start": 70, "theme": "sand", "sky": ((255, 140, 70), (255, 230, 165)), "far": (242, 178, 112), "near": (222, 142, 86), "cloud": (255, 244, 220), "stars": False, "ice": False, "snow": False, "embers": False, "accent": (255, 170, 70)},
    {"name": "FROZEN NONSENSE", "start": 130, "theme": "snow", "sky": ((98, 140, 212), (236, 246, 255)), "far": (206, 226, 246), "near": (172, 198, 230), "cloud": (255, 255, 255), "stars": False, "ice": True, "snow": True, "embers": False, "accent": (130, 220, 255)},
    {"name": "THE COLLAPSE", "start": 190, "theme": "stone", "sky": ((22, 12, 38), (150, 58, 66)), "far": (74, 46, 72), "near": (46, 30, 58), "cloud": (120, 80, 100), "stars": True, "ice": False, "snow": False, "embers": True, "accent": (255, 90, 70)},
]
ZONE_BLEND = 360

POINTS = {"coin": 200, "gem": 1000, "heart": 500, "power_up": 1000, "brick": 50, "kick_shell": 400, "time_second": 50}
FLAG_POINTS = [(320, 5000), (240, 2000), (160, 800), (80, 400), (0, 100)]   # (min height in px above the pole base, points)
GEM_TILES = {"1": "gem_blue", "2": "gem_green", "3": "gem_red", "4": "gem_yellow"}

SOLID_TILES = set("X=B?MDC")
ONE_WAY_TILE = "T"
DECOR_TILES = set("ayritx")
ENEMY_SPAWN_MARGIN = 80
PLATFORM_TILES = {"-": True, "_": False}      # True = moves vertically, False = moves laterally
PLATFORM_RANGE = {True: 5 * TILE_HEIGHT, False: 10 * TILE_WIDTH}
ONE_WAY_THICKNESS = 22

GRAVITY = 1.0
MAX_FALL_SPEED = 18
MAX_SPEED = 5.5
ACCELERATION = 0.7
FRICTION = 0.6
AIR_FRICTION = 0.25
ICE_ACCELERATION = 0.32
ICE_FRICTION = 0.08
JUMP_SPEED = 16.5
JUMP_CUT_SPEED = 6
DOUBLE_JUMP_SPEED = 14
WALL_SLIDE_SPEED = 2.6
WALL_JUMP_SPEED = 15
WALL_JUMP_PUSH = 7.5
WALL_LOCK_FRAMES = 10
SPRING_SPEED = 25
STOMP_BOUNCE = 11
STOMP_BOUNCE_HELD = 16
COYOTE_FRAMES = 7
JUMP_BUFFER_FRAMES = 8
DASH_SPEED = 13
DASH_FRAMES = 10
DASH_COOLDOWN = 50
POUND_SPEED = 19
POUND_RADIUS = 110
FIREBALL_SPEED = 8
FIREBALL_COOLDOWN = 18
MAX_FIREBALLS = 2
INVINCIBLE_FRAMES = 120
PLAYER_HITBOX = (26, 44)
PLAYER_DUCK_HEIGHT = 30
PLAYER_IMAGE_SIZE = (64, 64)
PLAYER_SPAWN = (2 * TILE_WIDTH, 12 * TILE_HEIGHT)
HURT_KNOCKBACK_X = 6
HURT_KNOCKBACK_Y = -9
SPIKE_BOUNCE_SPEED = -12
DEATH_JUMP_SPEED = -14
DEATH_FRAMES = 100
LEVEL_INTRO_FRAMES = 170
LEVEL_END_DELAY_FRAMES = 40
FLAG_SLIDE_SPEED = 4
FLAG_WAIT_FRAMES = 25
FLAG_WALK_SPEED = 2.5
PLAYER_COLORS = ("beige", "green", "pink", "purple", "yellow")
PLAYER_NAMES = {"beige": "BISCUIT", "green": "PICKLE", "pink": "GUMDROP", "purple": "GOBLIN", "yellow": "NUGGET"}

COMBO_FRAMES = 150
COMBO_MAX_MULTIPLIER = 10
COMBO_SHOUTS = {3: ("NICE!", GREEN), 5: ("WILD!", YELLOW), 8: ("CHAOS!!", ORANGE), 12: ("UNHINGED!!!", PINK)}
MENU_EVENT_FRAMES = 300
MENU_JUMP_FRAMES = 44
MENU_SHAKE_FRAMES = 26

SLOW_FACTOR = 3
SLOW_MAX_FRAMES = 360
PARCEL_DROP_VX = 1.8
PARCEL_DROP_VY = 6.5
PARCEL_SLOW_GRAVITY = 0.16
PARCEL_GRAVITY = 0.7
PARCEL_GRAB_RADIUS = 48
PARCEL_CATCH_RADIUS = 60
PARCEL_THIEF_RANGE = 320
PARCEL_THIEF_HEIGHT = 56
PARCEL_ASCENT_ACCEL = 0.12
PARCEL_ASCENT_SPEED = 7.0
JOSTLE_MAX = 100
JOSTLE_RESET = 30
JOSTLE_DECAY_DUCKING = 0.9
JOSTLE_DECAY_GROUND = 0.25
JOSTLE_DECAY_AIR = 0.1
CATCH_BONUS = 300

EXPLOSION_RADIUS = 110
BRICK_BLAST_RADIUS = 135
BOMB_FUSE_FRAMES = 70
CHASE_SPEED = 3.0
SNAIL_SHELL_RECOVER_FRAMES = 420
KICKED_SHELL_SPEED = 9
SHELL_KICK_GRACE_FRAMES = 14
CRUMBLE_FRAMES = 28
CRUMBLE_RESPAWN_FRAMES = 420

LEVEL_LAYOUT = r"""
................................................................................................................................................................................................................................................................................
................................................................................................................................................................................................................................................................................
.......................................................................................................................................................12.......................................................................................................................
......................................................................................q.......q......................................................TTTTTT.................................................................................................q..............o....
..........................................................................................q...........3.h...........f.................................=..=.........q....................................................q..................................................Z....
.....................................................................................................TTTTTT......e..........................e.........=..=.................................................................................................................Z....
..............................................................................................................e...............................e.......=..=............................f.............................................e................................=.....Z....
...............................................................................................................**...e.............-...................=..=..........................................................................................................==.....Z....
................B?M?B....U.......***................B?B.....................****.............................TTTTT....B?B.............................=..=...*****............B?B.......................................................B?B........=...............===.....Z....
............****..............................BB.................................................................................................4....=..=........................................................................................==.TT...........====.....Z....
..................................T...........BB.............*.*.*.*.................................................................................................._..........................................................................===.............=====.....Z....
...i..t..xx.i..g..i...ig..g.ik........t..i..O.BB123.g.g..n...........c..i..y.^^.y.i..*.*.*.*y*.*..imu.......j...j.......y.OO.nng.......i.r..........i..u....r.^^^...............m.w.g..O..i.c...R.............g..........^^.........O..g....k...====......j.....======r.i..Z..W.
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX.....XXXXXXXXXXXXXXXXXXXXXXXCCCCCCCCXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX.....XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX...XXXXXXXCCCCXXXXXXXX...XXXXXXXXXXXXXXX....~~~~XXXXXXXXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX.....XXXXXXXXXXXXXXXXXXXXXXX~~~l~l~~XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX.....XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX...XXXXXXX~~~~XXXXXXXX...XXXXXXXXXXXXXXX....~~~~XXXXXXXXXXXXXXXXXXXXXXXX
"""

SIGN_HINTS = [
    "Hi courier. ARROWS to move, SPACE to jump. Jump again in mid-air. You're not a rock.",
    "See that parcel on your back? Hard landings and hits shake it loose. DUCK to calm it.",
    "Parcel flies off? SLOW-MO! Click it, drag it back onto your courier. Don't drop it.",
    "? blocks pay coins. ! blocks pay in violence. Press X.",
    "Spiky slime. Can't stomp it. Dash it. Pound it. Or just cry.",
    "A bomb. Touch it and it lights. Stand close and you get launched. A lifestyle.",
    "SHIFT to dash. Dash THROUGH enemies. Yes, through.",
    "Thwomps drop when you walk under. Rude, but consistent.",
    "DOWN in mid-air = ground pound. Land on things. Satisfying.",
    "Ice. You will slide. This is on purpose.",
    "Hold toward a wall in mid-air, then SPACE. Wall jump. Climb the shaft, steal the loot.",
    "Checkpoint ahead. After it, the ground gets opinionated. RUN.",
    "The mailbox is the door. Just walk in. Parcel delivered. Probably.",
]

DEATH_QUIPS = [
    "Skill issue.",
    "That was a floor. Wasn't it?",
    "The parcel is fine. You? Less so.",
    "Gravity: 1. You: 0.",
    "Have you tried not dying?",
    "Bald strategy. Just like your hair.",
    "Somewhere, a slime is laughing.",
    "You were so close. To dying, I mean.",
    "Maybe this isn't your game.",
]
THEFT_QUIPS = [
    "You left it on the ground. Rookie.",
    "That thing now has a better delivery record than you.",
    "It went up. Parcels don't come back down.",
    "Finders keepers. Fliers weepers.",
    "Next time, hold it with both hands.",
]
INTRO_QUIPS = [
    "One parcel. One mailbox. Zero chill.",
    "Customer says: 'any time today'.",
    "Delivery fee does not cover this.",
    "Please do not shake the parcel. Too late.",
]
STOMP_SHOUTS = ["BONK!", "SPLAT!", "OOF!", "NOPE!", "YEET!", "SQUISH!"]
HURT_SHOUTS = ["OW!", "HEY!", "RUDE!", "OUCH!", "WHY?!"]
RANKS = {"S": "Certified Menace", "A": "Professional Pest", "B": "Decent Courier", "C": "Lost Parcel"}


pygame.init()
try:
    pygame.mixer.init()
    SOUND_ENABLED = True
except pygame.error:
    SOUND_ENABLED = False

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
screen_rect = screen.get_rect()
pygame.display.set_caption(GAME_TITLE)
clock = pygame.time.Clock()

IMAGE_CACHE = {}
FONT_CACHE = {}


def load_image(folder, name, size=None, flip=False):
    name = name + ".png"
    key = (folder, name, size, flip)
    if key in IMAGE_CACHE:
        return IMAGE_CACHE[key]
    image = pygame.image.load(SPRITE_DIR / folder / "Default" / name).convert_alpha()
    if size:
        image = pygame.transform.smoothscale(image, size)
    if flip:
        image = pygame.transform.flip(image, True, False)
    IMAGE_CACHE[key] = image
    return image


def load_icon(name, size):
    name = name + ".png"
    key = ("icon", name, size)
    if key not in IMAGE_CACHE:
        image = pygame.image.load(ICON_DIR / name).convert_alpha()
        IMAGE_CACHE[key] = pygame.transform.smoothscale(image, size)
    return IMAGE_CACHE[key]


def tile_image(name, size=(TILE_WIDTH, TILE_HEIGHT)):
    return load_image("Tiles", name, size)


class SilentSound:
    # stands in for a sound when the mixer or the file is missing
    def play(self):
        pass

    def set_volume(self, volume):
        pass


def load_sound(name, volume=0.5):
    if not SOUND_ENABLED:
        return SilentSound()
    try:
        sound = pygame.mixer.Sound(SOUND_DIR / name)
        sound.set_volume(volume)
        return sound
    except (pygame.error, FileNotFoundError):
        return SilentSound()


SOUND_FILES = {
    "jump": ("sfx_jump.ogg", 0.4),
    "double_jump": ("sfx_jump-high.ogg", 0.4),
    "coin": ("sfx_coin.ogg", 0.5),
    "gem": ("sfx_gem.ogg", 0.6),
    "bump": ("sfx_bump.ogg", 0.5),
    "hurt": ("sfx_hurt.ogg", 0.6),
    "throw": ("sfx_throw.ogg", 0.5),
    "magic": ("sfx_magic.ogg", 0.6),
    "disappear": ("sfx_disappear.ogg", 0.5),
    "select": ("sfx_select.ogg", 0.5),
}
SOUNDS = {name: load_sound(file, volume) for name, (file, volume) in SOUND_FILES.items()}


def get_font(size, bold=False):
    key = (size, bold)
    if key not in FONT_CACHE:
        font = pygame.font.Font(None, size)
        font.set_bold(bold)
        FONT_CACHE[key] = font
    return FONT_CACHE[key]


def draw_text(surface, text, size, position, color=WHITE, anchor="topleft", shadow=True, bold=False):
    font = get_font(size, bold)
    image = font.render(str(text), True, color)
    rect = image.get_rect(**{anchor: position})
    if shadow:
        surface.blit(font.render(str(text), True, INK), rect.move(2, 2))
    surface.blit(image, rect)
    return rect


def lerp(start, end, amount):
    return start + (end - start) * amount


def lerp_color(start_color, end_color, amount):
    return tuple(int(lerp(start_color[i], end_color[i], amount)) for i in range(3))


def key_down(*keys):
    pressed = pygame.key.get_pressed()
    return any(pressed[key] for key in keys)


def zone_for_column(column):
    index = 0
    for number, zone in enumerate(ZONES):
        if column >= zone["start"]:
            index = number
    return index


def build_sky(colors):
    sky_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    for y in range(SCREEN_HEIGHT):
        sky_surface_color = lerp_color(colors[0], colors[1], y / SCREEN_HEIGHT)
        pygame.draw.line(sky_surface, sky_surface_color, (0, y), (SCREEN_WIDTH, y))
    return sky_surface


def build_hills(width, base, amplitude, wavelength, phase, color):
    surface = pygame.Surface((width, SCREEN_HEIGHT), pygame.SRCALPHA)
    points = [(0, SCREEN_HEIGHT)]
    for x in range(0, width + 8, 8):
        y = base - amplitude * (0.5 + 0.5 * math.sin((x + phase) / wavelength * math.tau))
        points.append((x, y))
    points.append((width, SCREEN_HEIGHT))
    pygame.draw.polygon(surface, color + (255,), points)
    return surface


def build_vignette():
    surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    surface.fill((30, 50, 120, 50))
    for inset in range(70):
        alpha = int(150 * (1 - inset / 70) ** 3)
        border = (inset, inset, SCREEN_WIDTH - 2 * inset, SCREEN_HEIGHT - 2 * inset)
        pygame.draw.rect(surface, (8, 8, 40, alpha), border, 1)
    return surface


def load_player_frames(color):
    frames = {}
    states = ("idle", "walk_a", "walk_b", "jump", "duck", "hit", "front", "climb_a", "climb_b")
    for state in states:
        right = load_image("Characters", f"character_{color}_{state}", PLAYER_IMAGE_SIZE)
        frames[state] = {"right": right, "left": pygame.transform.flip(right, True, False)}
    return frames


class Backdrop:
    def __init__(self):
        self.skies = [build_sky(zone["sky"]) for zone in ZONES]
        self.far = [build_hills(640, 400, 90, 640, 0, zone["far"]) for zone in ZONES]
        self.near = [build_hills(800, 450, 70, 800, 200, zone["near"]) for zone in ZONES]
        rng = random.Random(7)
        self.blobs = [(rng.randint(0, 1600), rng.randint(40, 220), rng.randint(40, 90)) for _ in range(9)]
        self.stars = [(rng.randint(0, SCREEN_WIDTH), rng.randint(0, 360), rng.choice((1, 2, 2, 3)), rng.random() * 6) for _ in range(70)]
        self.moon = pygame.Surface((120, 120), pygame.SRCALPHA)
        pygame.draw.circle(self.moon, (255, 244, 200), (60, 60), 48)
        for crater_x, crater_y, crater_radius in ((44, 46, 9), (70, 70, 12), (74, 40, 6), (46, 78, 5)):
            pygame.draw.circle(self.moon, (236, 222, 176), (crater_x, crater_y), crater_radius)
        # every flake is [x, y, fall speed, phase, size]
        self.flakes = [[rng.random() * SCREEN_WIDTH, rng.random() * SCREEN_HEIGHT, rng.uniform(0.6, 2.0), rng.random() * 6, rng.choice((2, 3, 3, 4))] for _ in range(60)]

    def blend(self, camera_x):
        # returns (first zone, second zone, how far we are into the second one)
        center_x = camera_x + 400
        for number in range(1, len(ZONES)):
            boundary = ZONES[number]["start"] * TILE_WIDTH
            if abs(center_x - boundary) < ZONE_BLEND / 2:
                return number - 1, number, (center_x - (boundary - ZONE_BLEND / 2)) / ZONE_BLEND
        index = 0
        for number, zone in enumerate(ZONES):
            if center_x >= zone["start"] * TILE_WIDTH:
                index = number
        return index, index, 0.0

    def blit_pair(self, surface, layers, first, second, amount, position):
        surface.blit(layers[first], position)
        if second != first and amount > 0:
            layer = layers[second]
            layer.set_alpha(int(255 * amount))
            surface.blit(layer, position)
            layer.set_alpha(255)

    def draw_stars(self, surface, camera_x, time):
        for x, y, size, phase in self.stars:
            brightness = 0.55 + 0.45 * math.sin(time * 0.05 + phase)
            color = (int(255 * brightness), int(255 * brightness), int(230 * brightness))
            pygame.draw.circle(surface, color, (int((x - camera_x * 0.03) % SCREEN_WIDTH), y), size)

    def draw_weather(self, surface, zone, time):
        for flake in self.flakes:
            if zone["snow"]:
                flake[1] += flake[2]
                flake[0] += math.sin(time * 0.03 + flake[3]) * 0.6
                color = WHITE
            else:
                flake[1] -= flake[2] * 1.2
                flake[0] += math.sin(time * 0.05 + flake[3]) * 0.8
                color = (255, 150 + int(60 * math.sin(time * 0.1 + flake[3])), 60)
            if flake[1] > SCREEN_HEIGHT + 10:
                flake[1] = -10
            if flake[1] < -10:
                flake[1] = SCREEN_HEIGHT + 10
            flake[0] %= SCREEN_WIDTH
            flake_size = flake[4] if zone["snow"] else max(1, flake[4] - 1)
            pygame.draw.circle(surface, color, (int(flake[0]), int(flake[1])), flake_size)

    def draw(self, surface, camera_x, time, force_zone=None):
        if force_zone is None:
            first, second, amount = self.blend(camera_x)
        else:
            first, second, amount = force_zone, force_zone, 0.0
        self.blit_pair(surface, self.skies, first, second, amount, (0, 0))
        first_has_stars = 1.0 if ZONES[first]["stars"] else 0.0
        second_has_stars = 1.0 if ZONES[second]["stars"] else 0.0
        if lerp(first_has_stars, second_has_stars, amount) > 0.5:
            self.draw_stars(surface, camera_x, time)
        if first == 0 or second == 0:
            moon_weight = (1 - amount) if first == 0 else amount
            self.moon.set_alpha(int(255 * moon_weight))
            surface.blit(self.moon, (560 - (camera_x * 0.05) % 900 + 150, 70))
        cloud_color = lerp_color(ZONES[first]["cloud"], ZONES[second]["cloud"], amount)
        for x, y, size in self.blobs:
            cloud_x = (x - camera_x * 0.12 - time * 0.2) % 1900 - 150
            pygame.draw.ellipse(surface, cloud_color, (cloud_x, y, size * 2, size * 0.7))
            pygame.draw.ellipse(surface, cloud_color, (cloud_x + size * 0.5, y - size * 0.25, size * 1.2, size * 0.7))
        for layers, parallax in ((self.far, 0.25), (self.near, 0.5)):
            width = layers[0].get_width()
            offset = -int(camera_x * parallax) % width
            for position in (offset - width, offset, offset + width):
                if -width < position < SCREEN_WIDTH:
                    self.blit_pair(surface, layers, first, second, amount, (position, 0))
        dominant_zone = ZONES[first if amount < 0.5 else second]
        if dominant_zone["snow"] or dominant_zone["embers"]:
            self.draw_weather(surface, dominant_zone, time)


class Particle:
    def __init__(self, x, y, velocity_x, velocity_y, life, color=WHITE, size=4, gravity=0.3, image=None):
        self.x = x
        self.y = y
        self.velocity_x = velocity_x
        self.velocity_y = velocity_y
        self.life = life
        self.max_life = life
        self.color = color
        self.size = size
        self.gravity = gravity
        self.image = image

    def update(self):
        self.velocity_y += self.gravity
        self.x += self.velocity_x
        self.y += self.velocity_y
        self.life -= 1

    def draw(self, surface, camera_x):
        position = (int(self.x - camera_x), int(self.y))
        if self.image is not None:
            surface.blit(self.image, position)
            return
        size = max(1, int(self.size * self.life / self.max_life))
        pygame.draw.circle(surface, self.color, position, size)


class ScorePopup:
    life_frames = 55

    def __init__(self, text, x, y, color=WHITE, size=24):
        self.text = str(text)
        self.x = x
        self.y = y
        self.color = color
        self.size = size
        self.life = self.life_frames

    def update(self):
        self.y -= 1
        self.life -= 1

    def draw(self, surface, camera_x):
        draw_text(surface, self.text, self.size, (self.x - camera_x, self.y), self.color, "midbottom", bold=True)


class Body(pygame.sprite.Sprite):
    # float_x / float_y keep the sub pixel position, the rect only holds the rounded one
    def set_body(self, rect):
        self.rect = rect
        self.float_x = float(rect.x)
        self.float_y = float(rect.y)

    def sync_float(self):
        self.float_x = float(self.rect.x)
        self.float_y = float(self.rect.y)

    def move_x(self, level, distance):
        self.float_x += distance
        self.rect.x = int(round(self.float_x))
        hit = False
        if distance != 0:
            for tile_rect, tile, column, row in level.solid_tiles_near(self.rect):
                if distance > 0:
                    self.rect.right = tile_rect.left
                else:
                    self.rect.left = tile_rect.right
                self.float_x = float(self.rect.x)
                hit = True
        return hit

    def move_y(self, level, distance):
        self.float_y += distance
        self.rect.y = int(round(self.float_y))
        result = None
        hit_tiles = []
        if distance != 0:
            for tile_rect, tile, column, row in level.solid_tiles_near(self.rect):
                if distance > 0:
                    self.rect.bottom = tile_rect.top
                    result = "floor"
                else:
                    self.rect.top = tile_rect.bottom
                    result = "ceiling"
                    hit_tiles.append((tile_rect, tile, column, row))
                self.float_y = float(self.rect.y)
        return result, hit_tiles


class Platform(pygame.sprite.Sprite):
    # The "-" platforms go up and down, the "_" platforms go left and right, mario... i mean the courier
    # can jump through them from below and land on top of them.
    tiles = 3
    vertical_speed = 1.6
    lateral_speed = 2.0

    def __init__(self, position, moves_vertically, theme):
        super().__init__()
        self.moves_vertically = moves_vertically
        self.start = pygame.Vector2(position["x"], position["y"])
        self.rect = pygame.Rect(position["x"], position["y"], self.tiles * TILE_WIDTH, ONE_WAY_THICKNESS)
        self.travel = PLATFORM_RANGE[moves_vertically]
        self.speed = self.vertical_speed if moves_vertically else self.lateral_speed
        self.progress = 0.0
        self.direction = 1
        self.delta_x = 0            # how far it moved this frame, used to carry the player
        self.delta_y = 0
        tile_names = [f"terrain_{theme}_horizontal_left", f"terrain_{theme}_horizontal_middle", f"terrain_{theme}_horizontal_right"]
        self.image = pygame.Surface((self.tiles * TILE_WIDTH, TILE_HEIGHT), pygame.SRCALPHA)
        for index, name in enumerate(tile_names):
            self.image.blit(tile_image(name), (index * TILE_WIDTH, 0))

    def update(self, level):
        previous_position = self.rect.topleft
        self.progress += self.speed * self.direction
        if self.progress >= self.travel:
            self.progress = self.travel
            self.direction = -1
        elif self.progress <= 0:
            self.progress = 0
            self.direction = 1
        if self.moves_vertically:
            self.rect.y = int(self.start.y - self.progress + self.travel / 2)
        else:
            self.rect.x = int(self.start.x + self.progress)
        self.delta_x = self.rect.x - previous_position[0]
        self.delta_y = self.rect.y - previous_position[1]

    def draw(self, surface, camera_x):
        surface.blit(self.image, (self.rect.x - camera_x, self.rect.y))


class Item(pygame.sprite.Sprite):
    rise_speed = 2

    def __init__(self, kind, position):
        super().__init__()
        self.kind = kind
        self.image = tile_image("star" if kind == "star" else "heart")
        self.rect = pygame.Rect(position["x"] + 4, position["y"], TILE_WIDTH - 8, TILE_HEIGHT - 8)
        self.target_y = position["y"] - TILE_HEIGHT
        self.age = 0

    def update(self, level, game):
        self.age += 1
        if self.rect.y > self.target_y:
            self.rect.y -= self.rise_speed

    def draw(self, surface, camera_x):
        bob = math.sin(self.age * 0.12) * 3 if self.rect.y <= self.target_y else 0
        surface.blit(self.image, (self.rect.x - 4 - camera_x, self.rect.y - 4 + bob))


class Fireball(Body):
    bounce_speed = -8
    max_fall_speed = 12

    def __init__(self, position, direction):
        super().__init__()
        self.image = tile_image("fireball", (24, 24))
        self.set_body(pygame.Rect(position["x"] - 8, position["y"] - 8, 16, 16))
        self.velocity_x = FIREBALL_SPEED * direction
        self.velocity_y = 2
        self.angle = 0

    def update(self, level, game):
        self.angle = (self.angle + 18) % 360
        self.velocity_y = min(self.velocity_y + 0.8, self.max_fall_speed)
        if self.move_x(level, self.velocity_x):
            game.burst(self.rect.centerx, self.rect.centery, (255, 150, 40), 8)
            self.kill()
            return
        result, _ = self.move_y(level, self.velocity_y)
        if result == "floor":
            self.velocity_y = self.bounce_speed
        elif result == "ceiling":
            self.velocity_y = 2
        off_screen = self.rect.right < game.camera_x - 60 or self.rect.left > game.camera_x + SCREEN_WIDTH + 60
        if self.rect.top > level.height + 40 or off_screen:
            self.kill()

    def draw(self, surface, camera_x):
        rotated = pygame.transform.rotate(self.image, self.angle)
        surface.blit(rotated, rotated.get_rect(center=(self.rect.centerx - camera_x, self.rect.centery)))


class Enemy(Body):
    stompable = True
    harmful = True
    fireball_immune = False
    points = 100
    flying = False
    hitbox = (30, 26)
    image_size = (40, 40)
    folder = "Enemies"
    frame_names = ()
    frame_speed = 0.12
    faces_left = True
    hidden = False
    steals = True               # False = it can't carry the parcel away
    steal_speed = 2.4
    ascending = False

    def __init__(self, position):
        super().__init__()
        self.frames = [load_image(self.folder, name, self.image_size) for name in self.frame_names]
        self.frames_flipped = [pygame.transform.flip(frame, True, False) for frame in self.frames]
        rect = pygame.Rect(0, 0, *self.hitbox)
        rect.midbottom = (position["x"] + TILE_WIDTH // 2, position["y"] + TILE_HEIGHT)
        self.set_body(rect)
        self.velocity_x = -1.0
        self.velocity_y = 0.0
        self.animation_index = 0.0
        self.squished = 0
        self.flipped = False
        self.stealing = False
        self.patrol_velocity_x = 0.0
        self.rise = 0.0
        self.ascent_frames = 0
        self.image = self.frames[0]

    @property
    def active(self):
        return not self.squished and not self.flipped and not self.ascending

    def current_frames(self):
        facing_left = self.velocity_x < 0
        if not self.faces_left:
            facing_left = not facing_left
        return self.frames if facing_left else self.frames_flipped

    def knock_out(self):
        if self.flipped or self.ascending:
            return
        self.flipped = True
        self.velocity_y = -9
        self.velocity_x = random.choice((-2, 2))

    def squish(self):
        self.squished = 30
        self.velocity_x = 0

    def update(self, level, game):
        if self.ascending:
            self.ascend(game)
            return
        if self.flipped:
            self.velocity_y = min(self.velocity_y + GRAVITY, MAX_FALL_SPEED)
            self.float_x += self.velocity_x
            self.float_y += self.velocity_y
            self.rect.topleft = (int(self.float_x), int(self.float_y))
            if self.rect.top > level.height + 100:
                self.kill()
            return
        if self.squished:
            self.squished -= 1
            if self.squished <= 0:
                self.kill()
            return
        if game.thief is self:
            if not self.stealing:
                self.stealing = True
                self.patrol_velocity_x = self.velocity_x
            self.steal_step(level, game, pygame.Vector2(game.parcel.rect.center))
        else:
            if self.stealing:
                self.stealing = False
                self.resume_patrol()
            self.think(level, game)
        self.animation_index += self.frame_speed

    def steal_step(self, level, game, target):
        gap = target.x - self.rect.centerx
        direction = 1 if gap > 0 else -1
        probe_x = self.rect.right + 4 if direction > 0 else self.rect.left - 4
        no_floor = not level.is_solid_at(probe_x, self.rect.bottom + 4)
        self.velocity_x = direction * (0.01 if abs(gap) < 3 or no_floor else self.steal_speed)
        self.walk(level)

    def resume_patrol(self):
        if self.velocity_x != 0:
            self.velocity_x = math.copysign(abs(self.patrol_velocity_x), self.velocity_x)

    def begin_ascent(self):
        self.ascending = True
        self.rise = 0.0
        self.ascent_frames = 0
        self.sync_float()

    def ascend(self, game):
        self.ascent_frames += 1
        self.rise = min(self.rise + PARCEL_ASCENT_ACCEL, PARCEL_ASCENT_SPEED)
        self.float_y -= self.rise
        self.rect.y = int(self.float_y)
        self.rect.x = int(self.float_x + math.sin(self.ascent_frames * 0.18) * 7)
        self.animation_index += 0.3
        if self.ascent_frames % 3 == 0:
            trail_x = self.rect.centerx + random.uniform(-10, 10)
            trail_color = random.choice((YELLOW, WHITE, CYAN))
            game.spawn_particle(trail_x, self.rect.bottom, random.uniform(-0.6, 0.6), random.uniform(0.5, 1.5), 22, trail_color, random.randint(3, 5), 0.02)

    def walk(self, level, ledge_aware=False):
        self.velocity_y = min(self.velocity_y + GRAVITY, MAX_FALL_SPEED)
        if self.move_x(level, self.velocity_x):
            self.velocity_x = -self.velocity_x
        result, _ = self.move_y(level, self.velocity_y)
        if result in ("floor", "ceiling"):
            self.velocity_y = 0
        if ledge_aware and result == "floor":
            probe_x = self.rect.right + 4 if self.velocity_x > 0 else self.rect.left - 4
            if not level.is_solid_at(probe_x, self.rect.bottom + 4):
                self.velocity_x = -self.velocity_x
        if self.rect.top > level.height + 100:
            self.kill()
        return result

    def think(self, level, game):
        self.walk(level)

    def get_image(self):
        frames = self.current_frames()
        image = frames[int(self.animation_index) % len(frames)]
        if self.flipped:
            image = pygame.transform.flip(image, False, True)
        return image

    def draw(self, surface, camera_x):
        if self.hidden:
            return
        image = self.get_image()
        if self.flying:
            rect = image.get_rect(center=(self.rect.centerx - camera_x, self.rect.centery))
        else:
            rect = image.get_rect(midbottom=(self.rect.centerx - camera_x, self.rect.bottom + 1))
        surface.blit(image, rect)


class Slime(Enemy):
    frame_names = ("slime_normal_walk_a", "slime_normal_walk_b")
    frame_speed = 0.08

    def __init__(self, position):
        super().__init__(position)
        self.flat = load_image("Enemies", "slime_normal_flat", self.image_size)

    def get_image(self):
        if self.squished:
            return self.flat
        return super().get_image()


class SpikeSlime(Enemy):
    frame_names = ("slime_spike_walk_a", "slime_spike_walk_b")
    stompable = False
    points = 200
    hitbox = (30, 30)
    frame_speed = 0.08


class JumperSlime(Enemy):
    frame_names = ("slime_block_rest", "slime_block_jump")
    points = 250
    hitbox = (32, 30)
    rest_frames = 70
    jump_power = -13
    jump_speed_x = 2.6

    def __init__(self, position):
        super().__init__(position)
        self.velocity_x = 0.0
        self.timer = random.randint(10, 50)
        self.face = -1
        self.on_floor = False

    def think(self, level, game):
        self.hop(level, game.player.rect.centerx)

    def steal_step(self, level, game, target):
        self.timer += 1
        self.hop(level, target.x)

    def hop(self, level, aim_x):
        self.velocity_y = min(self.velocity_y + GRAVITY, MAX_FALL_SPEED)
        if self.move_x(level, self.velocity_x):
            self.velocity_x = -self.velocity_x
        result, _ = self.move_y(level, self.velocity_y)
        if result == "floor":
            self.velocity_y = 0
            self.velocity_x = 0
            self.on_floor = True
            self.timer += 1
            if self.timer > self.rest_frames:
                self.timer = 0
                self.face = 1 if aim_x > self.rect.centerx else -1
                self.velocity_y = self.jump_power
                self.velocity_x = self.jump_speed_x * self.face
                self.on_floor = False
        else:
            self.on_floor = False
            if result == "ceiling":
                self.velocity_y = 0

    def get_image(self):
        frames = self.frames if self.face < 0 else self.frames_flipped
        image = frames[0] if self.on_floor else frames[1]
        if self.flipped:
            image = pygame.transform.flip(image, False, True)
        return image


class Mouse(Enemy):
    frame_names = ("mouse_walk_a", "mouse_walk_b")
    points = 200
    hitbox = (32, 22)
    frame_speed = 0.2
    steal_speed = 3.4

    def __init__(self, position):
        super().__init__(position)
        self.velocity_x = -3.0

    def think(self, level, game):
        self.walk(level, ledge_aware=True)


class Snail(Enemy):
    frame_names = ("snail_walk_a", "snail_walk_b")
    points = 150
    hitbox = (32, 28)
    frame_speed = 0.07
    steal_speed = 1.6

    def __init__(self, position):
        super().__init__(position)
        self.shell_image = load_image("Enemies", "snail_shell", self.image_size)
        self.mode = "walk"
        self.mode_timer = 0
        self.kick_grace = 0
        self.velocity_x = -1.0

    @property
    def steals(self):
        return self.mode == "walk"

    @property
    def moving_shell(self):
        return self.mode == "shell" and self.velocity_x != 0

    def think(self, level, game):
        if self.kick_grace > 0:
            self.kick_grace -= 1
        if self.mode == "shell" and self.velocity_x == 0:
            self.mode_timer += 1
            if self.mode_timer > SNAIL_SHELL_RECOVER_FRAMES:
                self.mode = "walk"
                self.velocity_x = -1.0
                self.mode_timer = 0
        self.walk(level)

    def get_image(self):
        if self.mode == "shell":
            if self.flipped:
                return pygame.transform.flip(self.shell_image, False, True)
            return self.shell_image
        return super().get_image()


class Bee(Enemy):
    frame_names = ("bee_a", "bee_b")
    flying = True
    hitbox = (30, 26)
    points = 200
    frame_speed = 0.25
    patrol_range_x = 120
    bob_height = 35

    def __init__(self, position):
        super().__init__(position)
        self.rect.center = (position["x"] + TILE_WIDTH // 2, position["y"] + TILE_HEIGHT // 2)
        self.sync_float()
        self.origin_x = self.rect.centerx
        self.origin_y = self.rect.centery
        self.age = random.random() * 6
        self.velocity_x = -1.4

    def think(self, level, game):
        self.age += 0.05
        center_x = self.rect.centerx + self.velocity_x
        if abs(center_x - self.origin_x) > self.patrol_range_x:
            self.velocity_x = -self.velocity_x
        self.rect.centerx = int(center_x)
        self.rect.centery = int(self.origin_y + math.sin(self.age * 2) * self.bob_height)

    def steal_step(self, level, game, target):
        self.age += 0.05
        delta = target - pygame.Vector2(self.rect.center)
        if delta.length() > self.steal_speed:
            delta.scale_to_length(self.steal_speed)
        self.rect.center = (self.rect.centerx + round(delta.x), self.rect.centery + round(delta.y))
        if abs(delta.x) > 0.05:
            self.velocity_x = math.copysign(abs(self.velocity_x), delta.x)
        self.origin_x = self.rect.centerx
        self.origin_y = self.rect.centery - math.sin(self.age * 2) * self.bob_height


class Fly(Enemy):
    frame_names = ("fly_a", "fly_b")
    flying = True
    hitbox = (28, 28)
    points = 300
    frame_speed = 0.3
    chase_distance = 260
    idle_speed = 1.2
    chase_speed = 1.7

    def __init__(self, position):
        super().__init__(position)
        self.rect.center = (position["x"] + TILE_WIDTH // 2, position["y"] + TILE_HEIGHT // 2)
        self.exact_x = float(self.rect.centerx)
        self.exact_y = float(self.rect.centery)
        self.home = pygame.Vector2(self.exact_x, self.exact_y)
        self.age = random.random() * 6
        self.velocity_x = -1

    def move_towards(self, target, speed):
        delta = target - pygame.Vector2(self.exact_x, self.exact_y)
        if delta.length() > speed:
            delta.scale_to_length(speed)
        if abs(delta.x) > 0.05:
            self.velocity_x = delta.x
        self.exact_x += delta.x
        self.exact_y += delta.y
        self.rect.center = (int(self.exact_x), int(self.exact_y))

    def think(self, level, game):
        self.age += 0.08
        player = game.player
        target = pygame.Vector2(self.home.x, self.home.y + math.sin(self.age) * 10)
        speed = self.idle_speed
        player_close = abs(player.rect.centerx - self.exact_x) < self.chase_distance and abs(player.rect.centery - self.exact_y) < self.chase_distance
        if player_close and not player.dead:
            target = pygame.Vector2(player.rect.center)
            speed = self.chase_speed
        self.move_towards(target, speed)

    def steal_step(self, level, game, target):
        self.age += 0.08
        self.move_towards(target, self.steal_speed)


class Saw(Enemy):
    frame_names = ("saw_a", "saw_b")
    steals = False
    stompable = False
    fireball_immune = True
    flying = True
    hitbox = (30, 30)
    frame_speed = 0.3
    patrol_range = 3 * TILE_WIDTH

    def __init__(self, position):
        super().__init__(position)
        self.rect.center = (position["x"] + TILE_WIDTH // 2, position["y"] + TILE_HEIGHT // 2)
        self.origin_x = self.rect.centerx
        self.velocity_x = 1.8
        self.angle = 0

    def knock_out(self):
        pass

    def think(self, level, game):
        center_x = self.rect.centerx + self.velocity_x
        if abs(center_x - self.origin_x) > self.patrol_range:
            self.velocity_x = -self.velocity_x
        self.rect.centerx = int(center_x)
        self.angle = (self.angle + 14) % 360

    def get_image(self):
        base_image = self.frames[int(self.animation_index) % len(self.frames)]
        return pygame.transform.rotate(base_image, self.angle)


class Thwomp(Enemy):
    frame_names = ("block_idle", "block_fall", "block_rest")
    steals = False
    stompable = False
    fireball_immune = True
    points = 0
    hitbox = (38, 38)
    image_size = (46, 46)
    trigger_width = 46
    rest_frames = 45

    def __init__(self, position):
        super().__init__(position)
        self.rect.y = position["y"]
        self.float_y = float(self.rect.y)
        self.origin_y = self.rect.y
        self.mode = "idle"
        self.timer = 0
        self.velocity_x = 0

    def knock_out(self):
        pass

    def think(self, level, game):
        player = game.player
        if self.mode == "idle":
            under_it = abs(player.rect.centerx - self.rect.centerx) < self.trigger_width and player.rect.top > self.rect.bottom - 4
            if under_it and not player.dead:
                self.mode = "fall"
                self.velocity_y = 0
        elif self.mode == "fall":
            self.velocity_y = min(self.velocity_y + 1.2, 20)
            result, _ = self.move_y(level, self.velocity_y)
            if result == "floor":
                self.mode = "rest"
                self.timer = self.rest_frames
                game.shake = max(game.shake, 8)
                SOUNDS["bump"].play()
                for _ in range(8):
                    game.spawn_particle(self.rect.centerx, self.rect.bottom, random.uniform(-3, 3), random.uniform(-3, -0.5), 20, (230, 230, 230), 5, 0.2)
            elif self.rect.top > level.height:
                self.kill()
        elif self.mode == "rest":
            self.timer -= 1
            if self.timer <= 0:
                self.mode = "rise"
        elif self.mode == "rise":
            self.move_y(level, -2)
            if self.rect.y <= self.origin_y:
                self.rect.y = self.origin_y
                self.float_y = float(self.origin_y)
                self.mode = "idle"

    def get_image(self):
        index = {"idle": 0, "rise": 0, "fall": 1, "rest": 2}[self.mode]
        return self.frames[index]

    def draw(self, surface, camera_x):
        image = self.get_image()
        surface.blit(image, image.get_rect(center=(self.rect.centerx - camera_x, self.rect.centery)))


class LavaFish(Enemy):
    frame_names = ("fish_purple_up", "fish_purple_down")
    steals = False
    flying = True
    points = 250
    hitbox = (22, 26)
    jump_power = -17.5

    def __init__(self, position):
        super().__init__(position)
        self.surface_y = position["y"]
        self.rect.center = (position["x"] + TILE_WIDTH // 2, position["y"] + 36)
        self.sync_float()
        self.home_y = self.rect.centery
        self.exact_y = float(self.home_y)
        self.timer = random.randint(20, 90)
        self.velocity_y = 0.0
        self.velocity_x = 0.0
        self.airborne = False

    def think(self, level, game):
        if not self.airborne:
            self.timer -= 1
            if self.timer <= 0:
                self.airborne = True
                self.velocity_y = self.jump_power
        else:
            self.velocity_y += 0.8
            self.exact_y += self.velocity_y
            if self.exact_y >= self.home_y:
                self.exact_y = self.home_y
                self.airborne = False
                self.velocity_y = 0
                self.timer = random.randint(50, 110)
        self.rect.centery = int(self.exact_y)
        self.hidden = self.rect.bottom > self.surface_y + 12

    def get_image(self):
        image = self.frames[0] if self.velocity_y < 0 else self.frames[1]
        if self.flipped:
            image = pygame.transform.flip(image, False, True)
        return image


class Bomb(Enemy):
    folder = "Tiles"
    frame_names = ("bomb", "bomb_active")
    steals = False
    stompable = False
    harmful = False
    points = 0
    hitbox = (30, 30)

    def __init__(self, position):
        super().__init__(position)
        self.lit = False
        self.fuse = 0
        self.velocity_x = 0

    def ignite(self):
        if not self.lit:
            self.lit = True
            self.fuse = BOMB_FUSE_FRAMES
            SOUNDS["throw"].play()

    def knock_out(self):
        self.ignite()

    def think(self, level, game):
        self.velocity_y = min(self.velocity_y + GRAVITY, MAX_FALL_SPEED)
        result, _ = self.move_y(level, self.velocity_y)
        if result in ("floor", "ceiling"):
            self.velocity_y = 0
        if self.lit:
            self.fuse -= 1
            if self.fuse % 6 == 0:
                game.spawn_particle(self.rect.centerx + 6, self.rect.top - 4, random.uniform(-1, 1), random.uniform(-3, -1), 14, (255, 220, 90), 4, 0.1)
            if self.fuse <= 0:
                game.explode(self)
                self.kill()

    def get_image(self):
        if self.lit and (self.fuse // 5) % 2 == 0:
            return self.frames[1]
        return self.frames[0]


ENEMY_TILES = {"g": Slime, "k": SpikeSlime, "n": Snail, "e": Bee, "f": Fly, "m": Mouse, "w": Saw, "q": Thwomp, "j": JumperSlime, "l": LavaFish, "O": Bomb}


class Level:
    def __init__(self):
        self.layout = [list(row) for row in LEVEL_LAYOUT.strip("\n").split("\n")]
        self.rows = len(self.layout)
        self.cols = len(self.layout[0])
        self.width = self.cols * TILE_WIDTH
        self.height = self.rows * TILE_HEIGHT
        self.platforms = pygame.sprite.Group()
        self.coin_pops = []
        self.bumps = {}
        self.springs = {}
        self.crumbles = {}
        self.respawns = {}
        self.activated_checkpoints = set()
        self.signs = []
        self.pole_col = None
        self.pole_top_row = None
        self.pole_bottom_row = None
        self.door_rect = None
        self.door_open = False
        self.flag_y = 0
        self.spawn = PLAYER_SPAWN
        self.total_coins = 0
        self.total_gems = 0

        for row_index, row in enumerate(self.layout):
            for col_index, tile in enumerate(row):
                x = col_index * TILE_WIDTH
                y = row_index * TILE_HEIGHT
                if tile in PLATFORM_TILES:
                    theme = ZONES[zone_for_column(col_index)]["theme"]
                    self.platforms.add(Platform({"x": x, "y": y}, PLATFORM_TILES[tile], theme))
                    row[col_index] = "."
                elif tile == "i":
                    hint_index = min(len(self.signs), len(SIGN_HINTS) - 1)
                    self.signs.append((col_index, row_index, SIGN_HINTS[hint_index]))
                elif tile in "Zo":
                    self.pole_col = col_index
                    self.pole_top_row = row_index if self.pole_top_row is None else min(self.pole_top_row, row_index)
                    self.pole_bottom_row = row_index if self.pole_bottom_row is None else max(self.pole_bottom_row, row_index)
                elif tile == "W":
                    self.door_rect = pygame.Rect(x, y - TILE_HEIGHT, TILE_WIDTH, TILE_HEIGHT * 2)
                elif tile == "*":
                    self.total_coins += 1
                elif tile in GEM_TILES:
                    self.total_gems += 1

        self.flag_y = self.pole_top_row * TILE_HEIGHT + 4 if self.pole_top_row is not None else 0
        self.build_sprites()

    def build_sprites(self):
        self.sprites = {
            "B": tile_image("bricks_brown"),
            "?": tile_image("block_coin"),
            "M": tile_image("block_exclamation"),
            "D": tile_image("block_empty"),
            "=": tile_image("terrain_stone_block"),
            "C": tile_image("block_planks"),
            "^": tile_image("spikes"),
            "a": tile_image("bush"),
            "y": tile_image("cactus"),
            "r": tile_image("rock"),
            "i": tile_image("sign"),
            "x": tile_image("mushroom_red"),
            "h": tile_image("heart"),
            "u": tile_image("spring"),
            "W": tile_image("door_closed"),
        }
        self.torch = [tile_image("torch_on_a"), tile_image("torch_on_b")]
        self.door_closed_top = tile_image("door_closed_top")
        self.door_open_image = tile_image("door_open")
        self.door_open_top = tile_image("door_open_top")
        self.spring_out = tile_image("spring_out")
        self.lava_top = tile_image("lava_top")
        self.lava = tile_image("lava")
        self.flag_green = [tile_image("flag_green_a"), tile_image("flag_green_b")]
        self.flag_red = [tile_image("flag_red_a"), tile_image("flag_red_b")]
        self.flag_goal = [load_image("Tiles", "flag_green_a", (48, 48)), load_image("Tiles", "flag_green_b", (48, 48))]
        self.coin_base = tile_image("coin_gold")
        self.gems = {char: tile_image(name) for char, name in GEM_TILES.items()}
        block_variants = ("top", "top_left", "top_right", "left", "right", "center")
        self.terrain = {}
        self.one_way = {}
        for zone in ZONES:
            theme = zone["theme"]
            self.terrain[theme] = {name: tile_image(f"terrain_{theme}_block_{name}") for name in block_variants}
            self.one_way[theme] = {name: tile_image(f"terrain_{theme}_horizontal_{name}") for name in ("left", "middle", "right")}
        self.coin_spin = {}

    def zone_at(self, column):
        return ZONES[zone_for_column(column)]

    def tile_at(self, column, row):
        if column < 0 or column >= self.cols:
            return "X"
        if row < 0 or row >= self.rows:
            return "."
        return self.layout[row][column]

    def is_solid_at(self, x, y):
        return self.tile_at(int(x) // TILE_WIDTH, int(y) // TILE_HEIGHT) in SOLID_TILES

    def solid_tiles_near(self, rect):
        first_col = max(0, rect.left // TILE_WIDTH)
        last_col = min(self.cols - 1, (rect.right - 1) // TILE_WIDTH)
        first_row = max(0, rect.top // TILE_HEIGHT)
        last_row = min(self.rows - 1, (rect.bottom - 1) // TILE_HEIGHT)
        for row in range(first_row, last_row + 1):
            for column in range(first_col, last_col + 1):
                tile = self.layout[row][column]
                if tile in SOLID_TILES:
                    tile_rect = pygame.Rect(column * TILE_WIDTH, row * TILE_HEIGHT, TILE_WIDTH, TILE_HEIGHT)
                    yield tile_rect, tile, column, row

    def tiles_overlapping(self, rect):
        first_col = max(0, rect.left // TILE_WIDTH)
        last_col = min(self.cols - 1, (rect.right - 1) // TILE_WIDTH)
        first_row = max(0, rect.top // TILE_HEIGHT)
        last_row = min(self.rows - 1, (rect.bottom - 1) // TILE_HEIGHT)
        for row in range(first_row, last_row + 1):
            for column in range(first_col, last_col + 1):
                yield column, row, self.layout[row][column]

    def one_way_tiles_near(self, rect):
        for column, row, tile in self.tiles_overlapping(rect.inflate(0, 20)):
            if tile == ONE_WAY_TILE:
                yield pygame.Rect(column * TILE_WIDTH, row * TILE_HEIGHT, TILE_WIDTH, ONE_WAY_THICKNESS)

    def spawn_enemies(self, game):
        first_col = max(0, (game.camera_x - ENEMY_SPAWN_MARGIN) // TILE_WIDTH)
        last_col = min(self.cols - 1, (game.camera_x + SCREEN_WIDTH + ENEMY_SPAWN_MARGIN) // TILE_WIDTH)
        for row_index, row in enumerate(self.layout):
            for col_index in range(first_col, last_col + 1):
                build_enemy = ENEMY_TILES.get(row[col_index])
                if build_enemy:
                    row[col_index] = "~" if build_enemy is LavaFish else "."
                    position = {"x": col_index * TILE_WIDTH, "y": row_index * TILE_HEIGHT}
                    game.enemies.add(build_enemy(position))

    def add_coin_pop(self, x, y):
        self.coin_pops.append({"x": x, "y": y, "velocity_y": -12})

    def bump(self, column, row):
        self.bumps[(column, row)] = 12

    def update_crumbles(self, game):
        player = game.player
        if player.on_ground and not player.dead and player.flag_state is None:
            row = player.rect.bottom // TILE_HEIGHT
            for column in range(player.rect.left // TILE_WIDTH, (player.rect.right - 1) // TILE_WIDTH + 1):
                if self.tile_at(column, row) == "C" and (column, row) not in self.crumbles:
                    self.crumbles[(column, row)] = CRUMBLE_FRAMES
        for key in list(self.crumbles):
            self.crumbles[key] -= 1
            if self.crumbles[key] <= 0:
                del self.crumbles[key]
                column, row = key
                self.layout[row][column] = "."
                self.respawns[key] = CRUMBLE_RESPAWN_FRAMES
                SOUNDS["disappear"].play()
                game.break_tile_particles(self.sprites["C"], column * TILE_WIDTH, row * TILE_HEIGHT)
        for key in list(self.respawns):
            self.respawns[key] -= 1
            if self.respawns[key] <= 0:
                column, row = key
                tile_rect = pygame.Rect(column * TILE_WIDTH, row * TILE_HEIGHT, TILE_WIDTH, TILE_HEIGHT)
                if not tile_rect.colliderect(player.rect):
                    self.layout[row][column] = "C"
                    del self.respawns[key]

    def update(self, game):
        self.platforms.update(self)
        self.update_crumbles(game)
        for timers in (self.bumps, self.springs):
            for key in list(timers):
                timers[key] -= 1
                if timers[key] <= 0:
                    del timers[key]
        for coin in self.coin_pops[:]:
            coin["velocity_y"] += 0.9
            coin["y"] += coin["velocity_y"]
            if coin["velocity_y"] > 9:         # fell back near the block
                self.coin_pops.remove(coin)
        self.spawn_enemies(game)

    def coin_image(self, time):
        width = max(6, int(abs(math.cos(time * 0.08)) * TILE_WIDTH))
        if width not in self.coin_spin:
            self.coin_spin[width] = pygame.transform.smoothscale(self.coin_base, (width, TILE_HEIGHT))
        return self.coin_spin[width]

    def terrain_image(self, column, row):
        theme = self.zone_at(column)["theme"]
        solid_above = self.tile_at(column, row - 1) in SOLID_TILES
        solid_left = self.tile_at(column - 1, row) in SOLID_TILES
        solid_right = self.tile_at(column + 1, row) in SOLID_TILES
        if not solid_above:
            name = "top_left" if not solid_left else "top_right" if not solid_right else "top"
        else:
            name = "left" if not solid_left else "right" if not solid_right else "center"
        return self.terrain[theme][name]

    def draw_back(self, surface, camera_x, time):
        first_col = max(0, camera_x // TILE_WIDTH)
        last_col = min(self.cols - 1, first_col + SCREEN_WIDTH // TILE_WIDTH + 1)
        for row_index, row in enumerate(self.layout):
            for col_index in range(first_col, last_col + 1):
                tile = row[col_index]
                if tile in DECOR_TILES:
                    sprite = self.torch[int(time * 0.12 + col_index) % 2] if tile == "t" else self.sprites[tile]
                    surface.blit(sprite, (col_index * TILE_WIDTH - camera_x, row_index * TILE_HEIGHT))
        if self.door_rect:
            door_x = self.door_rect.x - camera_x
            door_top = self.door_open_top if self.door_open else self.door_closed_top
            door_bottom = self.door_open_image if self.door_open else self.sprites["W"]
            surface.blit(door_top, (door_x, self.door_rect.y))
            surface.blit(door_bottom, (door_x, self.door_rect.y + TILE_HEIGHT))
        if self.pole_col is not None:
            pole_x = self.pole_col * TILE_WIDTH + TILE_WIDTH // 2 - camera_x
            pole_top = self.pole_top_row * TILE_HEIGHT
            pole_bottom = (self.pole_bottom_row + 1) * TILE_HEIGHT
            pygame.draw.rect(surface, (50, 60, 80), (pole_x - 4, pole_top, 8, pole_bottom - pole_top))
            pygame.draw.rect(surface, (235, 240, 245), (pole_x - 3, pole_top, 6, pole_bottom - pole_top))
            pygame.draw.circle(surface, YELLOW, (pole_x, pole_top - 2), 8)
            pygame.draw.circle(surface, (255, 250, 200), (pole_x - 2, pole_top - 4), 3)
            flag = self.flag_goal[int(time * 0.08) % 2]
            surface.blit(flag, (pole_x - 6, self.flag_y))

    def draw_front(self, surface, camera_x, time):
        first_col = max(0, camera_x // TILE_WIDTH)
        last_col = min(self.cols - 1, first_col + SCREEN_WIDTH // TILE_WIDTH + 1)
        for row_index, row in enumerate(self.layout):
            for col_index in range(first_col, last_col + 1):
                tile = row[col_index]
                x = col_index * TILE_WIDTH - camera_x
                y = row_index * TILE_HEIGHT
                if tile == ".":
                    continue
                if tile in SOLID_TILES:
                    bump = self.bumps.get((col_index, row_index))
                    bump_offset = -int(math.sin(bump / 12 * math.pi) * 10) if bump else 0
                    shake = random.randint(-2, 2) if (col_index, row_index) in self.crumbles else 0
                    sprite = self.terrain_image(col_index, row_index) if tile == "X" else self.sprites[tile]
                    surface.blit(sprite, (x + shake, y + bump_offset))
                elif tile == ONE_WAY_TILE:
                    theme = self.zone_at(col_index)["theme"]
                    has_left = self.tile_at(col_index - 1, row_index) == ONE_WAY_TILE
                    has_right = self.tile_at(col_index + 1, row_index) == ONE_WAY_TILE
                    name = "middle" if has_left and has_right else "right" if has_left else "left" if has_right else "middle"
                    surface.blit(self.one_way[theme][name], (x, y))
                elif tile == "*":
                    image = self.coin_image(time + col_index * 7)
                    surface.blit(image, (x + (TILE_WIDTH - image.get_width()) // 2, y))
                elif tile in GEM_TILES:
                    surface.blit(self.gems[tile], (x, y + math.sin(time * 0.08 + col_index) * 3))
                elif tile == "h":
                    surface.blit(self.sprites["h"], (x, y + math.sin(time * 0.08 + col_index) * 3))
                elif tile == "^":
                    surface.blit(self.sprites["^"], (x, y))
                elif tile == "~":
                    lava_above = self.tile_at(col_index, row_index - 1) == "~"
                    sprite = self.lava if lava_above else self.lava_top
                    wave = 0 if lava_above else math.sin(time * 0.1 + col_index) * 2
                    surface.blit(sprite, (x, y + wave))
                elif tile == "u":
                    sprite = self.spring_out if (col_index, row_index) in self.springs else self.sprites["u"]
                    surface.blit(sprite, (x, y))
                elif tile == "c":
                    frames = self.flag_green if (col_index, row_index) in self.activated_checkpoints else self.flag_red
                    surface.blit(frames[int(time * 0.1) % 2], (x, y))
        for platform in self.platforms:
            platform.draw(surface, camera_x)
        for coin in self.coin_pops:
            surface.blit(self.coin_image(time), (coin["x"] - camera_x, coin["y"]))

    def draw_signs(self, surface, camera_x, player_rect):
        for column, row, hint in self.signs:
            sign_rect = pygame.Rect(column * TILE_WIDTH, row * TILE_HEIGHT, TILE_WIDTH, TILE_HEIGHT)
            if abs(player_rect.centerx - sign_rect.centerx) < 70:
                text = get_font(24).render(hint, True, WHITE)
                center_x = min(max(sign_rect.centerx - camera_x, text.get_width() // 2 + 24), SCREEN_WIDTH - text.get_width() // 2 - 24)
                text_rect = text.get_rect(midbottom=(center_x, sign_rect.top - 12))
                panel = text_rect.inflate(22, 16)
                pygame.draw.rect(surface, INK, panel, border_radius=10)
                pygame.draw.rect(surface, YELLOW, panel, 2, border_radius=10)
                surface.blit(text, text_rect)


class Player(Body):
    def __init__(self, color="beige"):
        super().__init__()
        self.color = color
        self.frames = load_player_frames(color)
        self.set_body(pygame.Rect(0, 0, *PLAYER_HITBOX))
        self.image = self.frames["idle"]["right"]
        self.reset((0, 0))
        self.lives = START_LIVES

    def reset(self, midbottom):
        self.rect.size = PLAYER_HITBOX
        self.rect.midbottom = midbottom
        self.sync_float()
        self.velocity_x = 0.0
        self.velocity_y = 0.0
        self.direction = "right"
        self.state = "idle"
        self.animation_index = 0.0
        self.on_ground = False
        self.ducking = False
        self.coyote = 0
        self.jump_buffer = 0
        self.jumping = False
        self.air_jumps = 1
        self.dash_timer = 0
        self.dash_cooldown = 0
        self.pounding = False
        self.invincible = 0
        self.hearts = START_HEARTS
        self.has_power = False
        self.shoot_cooldown = 0
        self.dead = False
        self.death_timer = 0
        self.flag_state = None
        self.flag_timer = 0
        self.riding = None
        self.hidden = False
        self.fall_speed = 0
        self.wall_dir = 0
        self.wall_lock = 0
        self.on_ice = False
        self.stuck = False

    def set_color(self, color):
        self.color = color
        self.frames = load_player_frames(color)

    def queue_jump(self):
        self.jump_buffer = JUMP_BUFFER_FRAMES

    def release_jump(self):
        if self.jumping and self.velocity_y < -JUMP_CUT_SPEED:
            self.velocity_y = -JUMP_CUT_SPEED
        self.jumping = False

    def queue_dash(self, game):
        can_dash = self.dash_cooldown <= 0 and not self.dead and self.flag_state is None and not self.pounding and not self.stuck
        if can_dash:
            self.dash_timer = DASH_FRAMES
            self.dash_cooldown = DASH_COOLDOWN
            game.add_jostle(8)
            self.velocity_y = 0
            self.velocity_x = DASH_SPEED if self.direction == "right" else -DASH_SPEED
            self.ducking = False
            SOUNDS["throw"].play()
            for _ in range(6):
                game.spawn_particle(self.rect.centerx, self.rect.bottom - 8, -self.velocity_x * 0.15 + random.uniform(-1, 1), random.uniform(-2, 0), 20, WHITE, 5, 0.05)

    def queue_pound(self, game):
        can_pound = not self.on_ground and not self.pounding and self.dash_timer <= 0 and not self.dead and self.flag_state is None
        if can_pound:
            self.pounding = True
            self.velocity_x = 0
            self.velocity_y = POUND_SPEED
            SOUNDS["double_jump"].play()

    def shoot(self, game):
        if not self.has_power or self.shoot_cooldown > 0 or self.dead or self.flag_state is not None:
            return
        if len(game.fireballs) >= MAX_FIREBALLS:
            return
        direction = 1 if self.direction == "right" else -1
        position = {"x": self.rect.centerx + direction * 18, "y": self.rect.centery}
        game.fireballs.add(Fireball(position, direction))
        self.shoot_cooldown = FIREBALL_COOLDOWN
        SOUNDS["throw"].play()

    def can_stand(self, level):
        test_rect = pygame.Rect(0, 0, PLAYER_HITBOX[0], PLAYER_HITBOX[1])
        test_rect.midbottom = self.rect.midbottom
        return not any(True for _ in level.solid_tiles_near(test_rect))

    def set_ducking(self, level, wants_duck):
        if wants_duck and not self.ducking and self.on_ground:
            bottom = self.rect.bottom
            self.rect.height = PLAYER_DUCK_HEIGHT
            self.rect.bottom = bottom
            self.float_y = float(self.rect.y)
            self.ducking = True
        elif not wants_duck and self.ducking and self.can_stand(level):
            bottom = self.rect.bottom
            self.rect.height = PLAYER_HITBOX[1]
            self.rect.bottom = bottom
            self.float_y = float(self.rect.y)
            self.ducking = False

    def hurt(self, game, source_x=None):
        if self.invincible > 0 or self.dead or self.flag_state is not None:
            return
        self.hearts -= 1
        game.shake = 10
        game.add_jostle(40)
        game.combo = 0
        game.combo_timer = 0
        SOUNDS["hurt"].play()
        game.burst(self.rect.centerx, self.rect.centery, RED, 10)
        if self.hearts <= 0:
            self.die(game)
            return
        game.popup(random.choice(HURT_SHOUTS), self.rect.centerx, self.rect.top - 6, RED, 28)
        self.invincible = INVINCIBLE_FRAMES
        self.stuck = False
        self.pounding = False
        self.dash_timer = 0
        push = 1 if source_x is None or self.rect.centerx >= source_x else -1
        self.velocity_x = HURT_KNOCKBACK_X * push
        self.velocity_y = HURT_KNOCKBACK_Y
        self.on_ground = False

    def die(self, game):
        if self.dead:
            return
        self.dead = True
        self.hearts = max(self.hearts, 0)
        self.death_timer = 0
        self.velocity_x = 0
        self.velocity_y = DEATH_JUMP_SPEED
        self.pounding = False
        self.dash_timer = 0
        self.has_power = False
        self.stuck = False
        self.ducking = False
        self.rect.height = PLAYER_HITBOX[1]
        game.combo = 0
        game.death_quip = random.choice(DEATH_QUIPS)
        SOUNDS["hurt"].play()

    def bounce_off(self, held_jump):
        self.velocity_y = -(STOMP_BOUNCE_HELD if held_jump else STOMP_BOUNCE)
        self.on_ground = False
        self.jumping = held_jump
        self.air_jumps = 1

    def pound_landing(self, game):
        self.pounding = False
        game.shake = 12
        game.add_jostle(25)
        SOUNDS["bump"].play()
        for index in range(14):
            angle = math.pi * index / 13
            game.spawn_particle(self.rect.centerx, self.rect.bottom, math.cos(angle) * 5, -abs(math.sin(angle)) * 3 - 1, 26, WHITE, 6, 0.2)
        for enemy in list(game.enemies):
            if not enemy.active or abs(enemy.rect.centerx - self.rect.centerx) > POUND_RADIUS or enemy.fireball_immune:
                continue
            if abs(enemy.rect.bottom - self.rect.bottom) > 30 or enemy.flying:
                continue
            if isinstance(enemy, Bomb):
                enemy.ignite()
            elif isinstance(enemy, Snail):
                enemy.mode = "shell"
                enemy.velocity_x = 0
                enemy.mode_timer = 0
                game.award_enemy(enemy, enemy.points)
            else:
                enemy.knock_out()
                game.award_enemy(enemy, enemy.points)

    def land(self, game):
        if self.fall_speed > 12:
            game.add_jostle((self.fall_speed - 12) * 3.6)
        if self.pounding:
            self.pound_landing(game)
        elif self.fall_speed > 8:
            for _ in range(5):
                dust_x = self.rect.centerx + random.randint(-8, 8)
                game.spawn_particle(dust_x, self.rect.bottom, random.uniform(-1.5, 1.5), random.uniform(-1.5, -0.2), 18, WHITE, 4, 0.05)
        self.air_jumps = 1

    def detect_wall(self, level):
        self.wall_dir = 0
        if self.on_ground or self.dash_timer > 0 or self.pounding or self.velocity_y < -2:
            return
        left = key_down(pygame.K_LEFT, pygame.K_a)
        right = key_down(pygame.K_RIGHT, pygame.K_d)
        for direction, pressed in ((-1, left), (1, right)):
            if not pressed:
                continue
            probe = self.rect.move(direction, 0)
            probe.height -= 6
            if any(True for _ in level.solid_tiles_near(probe)):
                self.wall_dir = direction
                return

    def handle_horizontal_input(self):
        left = key_down(pygame.K_LEFT, pygame.K_a)
        right = key_down(pygame.K_RIGHT, pygame.K_d)
        if self.ducking and self.on_ground:
            left = right = False
        if self.wall_lock > 0:
            left = right = False
        direction = (1 if right else 0) - (1 if left else 0)
        on_ice_ground = self.on_ice and self.on_ground
        acceleration = ICE_ACCELERATION if on_ice_ground else ACCELERATION
        if direction:
            self.direction = "right" if direction > 0 else "left"
            if direction * self.velocity_x < 0:
                self.velocity_x += direction * (acceleration + (ICE_FRICTION if on_ice_ground else FRICTION))
            else:
                self.velocity_x += direction * acceleration
            self.velocity_x = max(-MAX_SPEED, min(MAX_SPEED, self.velocity_x))
            if self.on_ground:
                self.state = "walk"
        else:
            friction = (ICE_FRICTION if self.on_ice else FRICTION) if self.on_ground else AIR_FRICTION
            if self.wall_lock > 0:
                friction = 0.1
            if self.velocity_x > friction:
                self.velocity_x -= friction
            elif self.velocity_x < -friction:
                self.velocity_x += friction
            else:
                self.velocity_x = 0

    def try_jump(self, game):
        if self.jump_buffer <= 0 or self.ducking:
            return
        if self.on_ground or self.coyote > 0:
            self.velocity_y = -JUMP_SPEED
            self.jumping = True
            self.on_ground = False
            self.coyote = 0
            self.jump_buffer = 0
            SOUNDS["jump"].play()
            for _ in range(4):
                game.spawn_particle(self.rect.centerx, self.rect.bottom, random.uniform(-1.2, 1.2), random.uniform(-1, 0), 16, WHITE, 4, 0.05)
        elif self.wall_dir != 0:
            self.velocity_y = -WALL_JUMP_SPEED
            self.velocity_x = -self.wall_dir * WALL_JUMP_PUSH
            self.direction = "left" if self.wall_dir > 0 else "right"
            self.wall_lock = WALL_LOCK_FRAMES
            game.add_jostle(5)
            self.jumping = True
            self.jump_buffer = 0
            self.air_jumps = 1
            self.wall_dir = 0
            SOUNDS["double_jump"].play()
            for _ in range(6):
                game.spawn_particle(self.rect.centerx, self.rect.centery, random.uniform(-2, 2), random.uniform(-1, 2), 18, WHITE, 4, 0.05)
        elif self.air_jumps > 0 and not self.pounding:
            self.velocity_y = -DOUBLE_JUMP_SPEED
            self.air_jumps -= 1
            game.add_jostle(4)
            self.jumping = True
            self.jump_buffer = 0
            SOUNDS["double_jump"].play()
            for index in range(8):
                angle = math.tau * index / 8
                game.spawn_particle(self.rect.centerx, self.rect.bottom, math.cos(angle) * 2, abs(math.sin(angle)) * 1.5, 20, WHITE, 5, 0.02)

    def update(self, level, game):
        if self.dead:
            self.update_death(game)
            return
        if self.flag_state is not None:
            self.update_flag(level, game)
            return
        self.jump_buffer = max(0, self.jump_buffer - 1)
        self.shoot_cooldown = max(0, self.shoot_cooldown - 1)
        self.dash_cooldown = max(0, self.dash_cooldown - 1)
        self.invincible = max(0, self.invincible - 1)
        self.wall_lock = max(0, self.wall_lock - 1)
        self.state = "idle"
        was_on_ground = self.on_ground
        if self.stuck and self.keep_hanging(level):
            self.velocity_x = 0.0
            self.velocity_y = 0.0
            self.jump_buffer = 0
            self.check_tiles(level, game)
            if self.velocity_y != 0:
                self.stuck = False
            self.animate()
            return
        self.detect_wall(level)
        if self.dash_timer > 0:
            self.dash_timer -= 1
            self.velocity_y = 0
            if self.dash_timer % 2 == 0:
                game.spawn_particle(self.rect.centerx, self.rect.centery, 0, 0, 14, WHITE, 6, 0)
            if self.dash_timer == 0:
                self.velocity_x = max(-MAX_SPEED, min(MAX_SPEED, self.velocity_x))
        elif not self.pounding:
            self.handle_horizontal_input()
        wants_duck = key_down(pygame.K_DOWN, pygame.K_s) and self.on_ground
        self.set_ducking(level, wants_duck or (self.ducking and not self.can_stand(level)))
        self.coyote = COYOTE_FRAMES if self.on_ground else max(0, self.coyote - 1)
        self.try_jump(game)
        if self.dash_timer <= 0:
            max_fall = MAX_FALL_SPEED if not self.pounding else POUND_SPEED
            self.velocity_y = min(self.velocity_y + GRAVITY, max_fall)
            if self.wall_dir != 0 and self.velocity_y > WALL_SLIDE_SPEED:
                self.velocity_y = WALL_SLIDE_SPEED
                if game.frame % 5 == 0:
                    game.spawn_particle(self.rect.centerx + self.wall_dir * 12, self.rect.centery, 0, 1, 14, WHITE, 3, 0.05)
        if self.riding is not None:
            self.float_x += self.riding.delta_x
            self.rect.x = int(round(self.float_x))
        self.move_x(level, self.velocity_x)
        if self.rect.left < game.camera_x:
            self.rect.left = game.camera_x
            self.float_x = float(self.rect.x)
            self.velocity_x = max(self.velocity_x, 0)
        if self.rect.right > level.width:
            self.rect.right = level.width
            self.float_x = float(self.rect.x)
        if self.dash_timer > 0 and abs(self.velocity_x) < 1:
            self.dash_timer = 0
        previous_bottom = self.rect.bottom
        self.fall_speed = self.velocity_y
        result, hit_tiles = self.move_y(level, self.velocity_y)
        self.on_ground = False
        self.riding = None
        if result == "floor":
            self.on_ground = True
            self.velocity_y = 0
        elif result == "ceiling":
            self.velocity_y = 0
            self.pick_block(level, game, hit_tiles)
            if key_down(pygame.K_SPACE, pygame.K_UP, pygame.K_w) and self.ceiling_above(level):
                self.stuck = True
                self.velocity_x = 0.0
                self.jump_buffer = 0
                self.pounding = False
                self.dash_timer = 0
        elif self.velocity_y < 0:
            self.check_hidden_block(level, game)
        self.land_on_platforms(level, previous_bottom)
        if self.on_ground:
            self.on_ice = level.zone_at(self.rect.centerx // TILE_WIDTH)["ice"] and self.riding is None
            if not was_on_ground:
                self.land(game)
            self.jumping = False
        self.check_tiles(level, game)
        if self.rect.top > level.height + 60:
            self.die(game)
        self.animate()

    def ceiling_above(self, level):
        probe = pygame.Rect(self.rect.x, self.rect.top - 2, self.rect.width, 2)
        return any(True for _ in level.solid_tiles_near(probe))

    def keep_hanging(self, level):
        hold_pressed = key_down(pygame.K_SPACE, pygame.K_UP, pygame.K_w)
        if not hold_pressed or key_down(pygame.K_DOWN, pygame.K_s) or not self.ceiling_above(level):
            self.stuck = False
            self.jumping = False
        return self.stuck

    def land_on_platforms(self, level, previous_bottom):
        if self.velocity_y < 0:
            return
        for one_way in level.one_way_tiles_near(self.rect):
            if self.rect.colliderect(one_way) and previous_bottom <= one_way.top + 2:
                self.rect.bottom = one_way.top
                self.float_y = float(self.rect.y)
                self.on_ground = True
                self.velocity_y = 0
        for platform in level.platforms:
            tolerance = 8 + abs(platform.delta_y)
            if self.rect.colliderect(platform.rect.inflate(0, 4)) and previous_bottom <= platform.rect.top + tolerance:
                self.rect.bottom = platform.rect.top
                self.float_y = float(self.rect.y)
                self.on_ground = True
                self.velocity_y = 0
                self.riding = platform

    def check_hidden_block(self, level, game):
        head = pygame.Rect(self.rect.x, self.rect.top - 4, self.rect.width, 6)
        for column, row, tile in level.tiles_overlapping(head):
            if tile == "U" and self.rect.top > row * TILE_HEIGHT + TILE_HEIGHT // 2 - 8 and self.velocity_y < 0:
                self.rect.top = row * TILE_HEIGHT + TILE_HEIGHT
                self.float_y = float(self.rect.y)
                self.velocity_y = 0
                block_rect = pygame.Rect(column * TILE_WIDTH, row * TILE_HEIGHT, TILE_WIDTH, TILE_HEIGHT)
                self.pick_block(level, game, [(block_rect, "U", column, row)])
                return

    def pick_block(self, level, game, hit_tiles):
        if not hit_tiles:
            return
        hit_tiles.sort(key=lambda hit: abs(hit[0].centerx - self.rect.centerx))
        tile_rect, tile, column, row = hit_tiles[0]
        game.hit_block(level, column, row, tile, self)

    def check_tiles(self, level, game):
        hitbox = self.rect
        for column, row, tile in level.tiles_overlapping(hitbox):
            x = column * TILE_WIDTH
            y = row * TILE_HEIGHT
            if tile == "*":
                level.layout[row][column] = "."
                game.collect_coin(x + TILE_WIDTH // 2, y)
            elif tile in GEM_TILES:
                level.layout[row][column] = "."
                game.collect_gem(x + TILE_WIDTH // 2, y)
            elif tile == "h":
                level.layout[row][column] = "."
                game.collect_heart(x + TILE_WIDTH // 2, y)
            elif tile == "~":
                if hitbox.colliderect(pygame.Rect(x, y + 12, TILE_WIDTH, TILE_HEIGHT - 12)):
                    self.die(game)
                    return
            elif tile == "^":
                if hitbox.colliderect(pygame.Rect(x + 4, y + 20, TILE_WIDTH - 8, TILE_HEIGHT - 20)):
                    self.hurt(game, x + TILE_WIDTH // 2)
                    if not self.dead:
                        self.velocity_y = SPIKE_BOUNCE_SPEED
            elif tile == "u":
                if self.velocity_y >= 0 and hitbox.colliderect(pygame.Rect(x, y + 20, TILE_WIDTH, TILE_HEIGHT - 20)):
                    self.velocity_y = -SPRING_SPEED
                    self.jumping = False
                    self.on_ground = False
                    self.air_jumps = 1
                    self.pounding = False
                    level.springs[(column, row)] = 12
                    game.add_jostle(12)
                    SOUNDS["double_jump"].play()
            elif tile == "c":
                if (column, row) not in level.activated_checkpoints:
                    level.activated_checkpoints.add((column, row))
                    game.checkpoint = (x + TILE_WIDTH // 2, y + TILE_HEIGHT)
                    SOUNDS["magic"].play()
                    game.popup("CHECKPOINT", x + TILE_WIDTH // 2, y - 6, GREEN)
            elif tile == "R":
                level.layout[row][column] = "."
                game.start_chase()
            elif tile in "Zo":
                if game.parcel.state != "carried":
                    game.parcel_reminder()
                    continue
                self.start_flag(level, game)
                return
        for item in list(game.items):
            if item.rect.colliderect(hitbox) and item.rect.y <= item.target_y + 4:
                game.collect_item(item)

    def start_flag(self, level, game):
        pole_x = level.pole_col * TILE_WIDTH + TILE_WIDTH // 2
        pole_bottom = (level.pole_bottom_row + 1) * TILE_HEIGHT
        points = game.flag_points(pole_bottom - self.rect.bottom)
        game.add_score(points)
        game.popup(points, pole_x + 50, self.rect.top, YELLOW, 30)
        self.flag_state = "slide"
        self.flag_timer = 0
        self.pole_x = pole_x
        self.pole_bottom = pole_bottom
        self.velocity_x = 0
        self.velocity_y = 0
        self.dash_timer = 0
        self.pounding = False
        self.invincible = 0
        self.direction = "right"
        self.ducking = False
        self.rect.height = PLAYER_HITBOX[1]
        self.rect.right = pole_x + 8
        self.float_x = float(self.rect.x)
        game.chase_x = None
        game.shout("MADE IT!", GREEN)

    def update_flag(self, level, game):
        self.flag_timer += 1
        if self.flag_state == "slide":
            self.rect.y += FLAG_SLIDE_SPEED
            level.flag_y = min(level.flag_y + FLAG_SLIDE_SPEED, self.pole_bottom - 52)
            if self.rect.bottom >= self.pole_bottom:
                self.rect.bottom = self.pole_bottom
                self.flag_state = "wait"
                self.flag_timer = 0
                self.direction = "left"
            self.float_y = float(self.rect.y)
            self.state = "jump"
        elif self.flag_state == "wait":
            self.state = "idle"
            if self.flag_timer > FLAG_WAIT_FRAMES:
                self.flag_state = "walk"
                self.direction = "right"
                self.rect.left = self.pole_x + 14
                self.float_x = float(self.rect.x)
        elif self.flag_state == "walk":
            self.velocity_y = min(self.velocity_y + GRAVITY, MAX_FALL_SPEED)
            self.move_x(level, FLAG_WALK_SPEED)
            result, _ = self.move_y(level, self.velocity_y)
            if result == "floor":
                self.velocity_y = 0
                self.on_ground = True
            self.state = "walk"
            self.animation_index += 0.2
            if level.door_rect and self.rect.centerx >= level.door_rect.centerx:
                self.flag_state = "enter"
                self.flag_timer = 0
                level.door_open = True
                SOUNDS["magic"].play()
        elif self.flag_state == "enter":
            self.state = "idle"
            self.velocity_x = 0
            self.hidden = self.flag_timer > 15
            if self.flag_timer > LEVEL_END_DELAY_FRAMES:
                self.flag_state = "done"
        self.animate()

    def update_death(self, game):
        self.death_timer += 1
        self.velocity_y = min(self.velocity_y + GRAVITY * 0.9, MAX_FALL_SPEED)
        self.float_y += self.velocity_y
        self.rect.y = int(self.float_y)
        self.state = "hit"
        self.animate()

    def animate(self):
        if self.state == "walk" and self.flag_state is None:
            self.animation_index += 0.1 + 0.03 * abs(self.velocity_x)
        if self.dead:
            self.state = "hit"
        elif self.flag_state in ("slide",):
            self.state = "jump"
        elif self.flag_state is None:
            if self.stuck:
                self.state = "climb"
            elif self.ducking:
                self.state = "duck"
            elif self.wall_dir != 0 and not self.on_ground:
                self.state = "climb"
            elif not self.on_ground:
                self.state = "jump"
        if self.state == "walk":
            name = "walk_a" if int(self.animation_index) % 2 == 0 else "walk_b"
        elif self.state == "climb":
            name = "climb_a" if self.stuck or (int(self.animation_index * 4) // 2) % 2 == 0 else "climb_b"
            self.animation_index += 0.05
        else:
            name = self.state
        self.image = self.frames[name][self.direction]

    def draw_parcel_on_back(self, surface, rect, time, jostle):
        ratio = min(1.0, jostle / JOSTLE_MAX)
        parcel_image = tile_image("block_strong_exclamation", (22, 22))
        side = -1 if self.direction == "right" else 1
        bob = math.sin(time * 0.3) * 1.5 if self.state == "walk" else 0
        shake = ratio * 3
        parcel_x = rect.centerx + side * 12 - 11 + random.uniform(-shake, shake)
        parcel_y = rect.centery - 4 + bob + random.uniform(-shake, shake)
        surface.blit(parcel_image, (parcel_x, parcel_y))
        if ratio > 0.7 and (int(time) // 4) % 2 == 0:
            draw_text(surface, "!", 34, (rect.centerx, rect.top - 2), RED, "midbottom", bold=True)

    def draw(self, surface, camera_x, time, parcel_carried=True, jostle=0.0):
        if self.hidden:
            return
        if self.invincible > 0 and not self.dead and (self.invincible // 4) % 2 == 0:
            return
        image = self.image
        rect = image.get_rect(midbottom=(self.rect.centerx - camera_x, self.rect.bottom))
        if self.dash_timer > 0:
            ghost = image.copy()
            ghost.set_alpha(110)
            surface.blit(ghost, rect.move(-int(self.velocity_x * 1.6), 0))
        if not self.dead and parcel_carried:
            self.draw_parcel_on_back(surface, rect, time, jostle)
        surface.blit(image, rect)
        if self.has_power and not self.dead:
            angle = time * 0.1
            star = tile_image("star", (16, 16))
            surface.blit(star, (rect.centerx - 8 + math.cos(angle) * 22, rect.centery - 8 + math.sin(angle) * 22))


class Parcel(Body):
    def __init__(self):
        super().__init__()
        self.image = tile_image("block_strong_exclamation", (26, 26))
        self.set_body(pygame.Rect(0, 0, 20, 20))
        self.state = "carried"        # carried, flying, grabbed, ground or stolen
        self.velocity_x = 0.0
        self.velocity_y = 0.0
        self.age = 0

    def drop(self, player):
        direction = 1 if player.direction == "right" else -1
        self.rect.center = (player.rect.centerx - direction * 14, player.rect.centery - 2)
        self.sync_float()
        self.velocity_x = -direction * PARCEL_DROP_VX + player.velocity_x * 0.2
        self.velocity_y = -PARCEL_DROP_VY
        self.state = "flying"

    def follow(self, target):
        center_x = self.rect.centerx + (target.x - self.rect.centerx) * 0.4
        center_y = self.rect.centery + (target.y - self.rect.centery) * 0.4
        self.rect.center = (round(center_x), round(center_y))
        self.sync_float()
        self.velocity_x = 0.0
        self.velocity_y = 0.0

    def physics(self, level, gravity):
        self.age += 1
        self.velocity_y = min(self.velocity_y + gravity, 14)
        if self.move_x(level, self.velocity_x):
            self.velocity_x = -self.velocity_x * 0.4
        previous_bottom = self.rect.bottom
        result, _ = self.move_y(level, self.velocity_y)
        if result == "ceiling":
            self.velocity_y = 0
        landed = result == "floor"
        if not landed and self.velocity_y > 0:
            surfaces = list(level.one_way_tiles_near(self.rect)) + [platform.rect for platform in level.platforms]
            for surface_rect in surfaces:
                if self.rect.colliderect(surface_rect) and previous_bottom <= surface_rect.top + 2:
                    self.rect.bottom = surface_rect.top
                    self.float_y = float(self.rect.y)
                    landed = True
        if landed:
            self.velocity_y = 0
            self.velocity_x = 0 if abs(self.velocity_x) < 0.3 else self.velocity_x * 0.5
            self.state = "ground"
        elif self.state == "ground":
            self.state = "flying"

    def draw(self, surface, camera_x, time, slowmo):
        center = (self.rect.centerx - camera_x, self.rect.centery)
        if self.state in ("flying", "grabbed"):
            if slowmo:
                radius = 30 + int(math.sin(time * 0.35) * 4)
                pygame.draw.circle(surface, YELLOW, center, radius, 3)
            spin = (self.age * 5) % 360 if self.state == "flying" else 0
            surface.blit(pygame.transform.rotate(self.image, spin), self.image.get_rect(center=center))
        elif self.state == "ground":
            bob = abs(math.sin(time * 0.15)) * 5
            surface.blit(self.image, self.image.get_rect(midbottom=(center[0], self.rect.bottom + 1)))
            draw_text(surface, "!", 30, (center[0], self.rect.top - 8 - bob), YELLOW, "midbottom", bold=True)
        elif self.state == "stolen":
            surface.blit(self.image, self.image.get_rect(midbottom=(center[0], self.rect.bottom + 1)))


class Game:
    def __init__(self):
        self.backdrop = Backdrop()
        self.state = "menu"
        self.player = Player()
        self.color_index = 0
        self.time_counter = 0
        self.world = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.pause_selected = 0
        self.pause_background = None
        self.menu_time = 0
        self.menu_selected = 0
        self.menu_help = False
        self.score = 0
        self.coins = 0
        self.gems = 0
        self.kills = 0
        self.best_combo = 0
        self.time_left = LEVEL_TIME
        self.checkpoint = None
        self.camera_x = 0
        self.shake = 0
        self.frame = 0
        self.intro_timer = 0
        self.tally_timer = 0
        self.tally_bonus = 0
        self.result_timer = 0
        self.combo = 0
        self.combo_timer = 0
        self.chase_x = None
        self.shouts = []
        self.parcel = Parcel()
        self.thief = None
        self.jostle = 0.0
        self.slowmo = False
        self.slow_frame = 0
        self.slow_timer = 0
        self.parcel_drops = 0
        self.parcel_lost = 0
        self.parcel_warning = 0
        self.prev_cursor = pygame.Vector2(0, 0)
        self.vignette = build_vignette()
        self.death_quip = random.choice(DEATH_QUIPS)
        self.intro_quip = random.choice(INTRO_QUIPS)
        self.level = Level()
        self.new_groups()

    def new_groups(self):
        self.enemies = pygame.sprite.Group()
        self.items = pygame.sprite.Group()
        self.fireballs = pygame.sprite.Group()
        self.particles = []
        self.popups = []

    def start_new_game(self):
        self.player.lives = START_LIVES
        self.score = 0
        self.coins = 0
        self.gems = 0
        self.kills = 0
        self.best_combo = 0
        self.parcel_drops = 0
        self.parcel_lost = 0
        self.checkpoint = None
        self.intro_quip = random.choice(INTRO_QUIPS)
        self.load_level()
        self.state = "intro"
        self.intro_timer = 0

    def load_level(self):
        self.level = Level()
        self.new_groups()
        self.chase_x = None
        self.combo = 0
        self.combo_timer = 0
        self.shouts = []
        self.parcel.state = "carried"
        self.thief = None
        self.jostle = 0.0
        self.slowmo = False
        self.slow_timer = 0
        spawn = self.checkpoint or self.level.spawn
        if self.checkpoint:
            whole_level = pygame.Rect(0, 0, self.level.width, self.level.height)
            for column, row, tile in self.level.tiles_overlapping(whole_level):
                flag_position = (column * TILE_WIDTH + TILE_WIDTH // 2, row * TILE_HEIGHT + TILE_HEIGHT)
                if tile == "c" and flag_position == self.checkpoint:
                    self.level.activated_checkpoints.add((column, row))
        self.player.reset(spawn)
        self.time_left = LEVEL_TIME
        self.time_counter = 0
        self.camera_x = max(0, min(spawn[0] - 400, self.level.width - SCREEN_WIDTH))
        self.shake = 0

    def spawn_particle(self, x, y, velocity_x, velocity_y, life, color=WHITE, size=4, gravity=0.3, image=None):
        self.particles.append(Particle(x, y, velocity_x, velocity_y, life, color, size, gravity, image))

    def shout(self, text, color=WHITE):
        self.shouts.append({"text": text, "color": color, "life": 70})

    def award_enemy(self, enemy, base_points):
        if base_points <= 0:
            return
        self.kills += 1
        self.combo += 1
        self.combo_timer = COMBO_FRAMES
        self.best_combo = max(self.best_combo, self.combo)
        points = base_points * min(self.combo, COMBO_MAX_MULTIPLIER)
        self.add_score(points)
        label = f"{points}" if self.combo < 2 else f"{points}  x{self.combo}"
        popup_color = YELLOW if self.combo >= 3 else WHITE
        self.popup(label, enemy.rect.centerx, enemy.rect.top, popup_color, 24 + min(self.combo, 8) * 2)
        SOUNDS["disappear"].play()
        self.burst(enemy.rect.centerx, enemy.rect.centery, WHITE, 8)
        if self.combo in COMBO_SHOUTS:
            text, color = COMBO_SHOUTS[self.combo]
            self.shout(text, color)
        if self.combo == 10:
            self.player.lives += 1
            self.popup("1UP", self.player.rect.centerx, self.player.rect.top - 30, GREEN, 32)

    def add_score(self, points):
        self.score += points

    def popup(self, text, x, y, color=WHITE, size=24):
        self.popups.append(ScorePopup(text, x, y, color, size))

    def burst(self, x, y, color, amount=8):
        for _ in range(amount):
            self.spawn_particle(x, y, random.uniform(-3, 3), random.uniform(-4, 1), random.randint(14, 26), color, random.randint(3, 6), 0.25)

    def break_tile_particles(self, sprite, x, y):
        half = TILE_WIDTH // 2
        # (offset_x, offset_y, velocity_x, velocity_y) for each quarter of the tile
        pieces = [(0, 0, -3, -9), (half, 0, 3, -9), (0, half, -2, -5), (half, half, 2, -5)]
        for offset_x, offset_y, velocity_x, velocity_y in pieces:
            piece_image = sprite.subsurface((offset_x, offset_y, half, half)).copy()
            self.spawn_particle(x + offset_x, y + offset_y, velocity_x, velocity_y, 50, WHITE, 4, 0.6, piece_image)

    def flag_points(self, height):
        for min_height, points in FLAG_POINTS:
            if height >= min_height:
                return points
        return 100

    def start_chase(self):
        if self.chase_x is None:
            self.chase_x = self.camera_x - 60
            self.shout("RUN!!", RED)
            self.shake = 20
            SOUNDS["hurt"].play()

    def collect_coin(self, x, y):
        self.coins += 1
        self.add_score(POINTS["coin"])
        SOUNDS["coin"].play()
        self.burst(x, y + 16, YELLOW, 5)
        if self.coins >= 100:
            self.coins = 0
            self.player.lives += 1
            self.popup("1UP", x, y, GREEN)

    def collect_gem(self, x, y):
        self.gems += 1
        self.add_score(POINTS["gem"])
        SOUNDS["gem"].play()
        self.popup(POINTS["gem"], x, y, CYAN)
        self.burst(x, y + 16, CYAN, 10)

    def collect_heart(self, x, y):
        if self.player.hearts < MAX_HEARTS:
            self.player.hearts += 1
        self.add_score(POINTS["heart"])
        SOUNDS["magic"].play()
        self.popup("+1", x, y, RED)
        self.burst(x, y + 16, RED, 8)

    def collect_item(self, item):
        if item.kind == "star":
            self.player.has_power = True
            self.add_score(POINTS["power_up"])
            self.popup("FIRE! press X", item.rect.centerx, item.rect.top, YELLOW)
        else:
            self.collect_heart(item.rect.centerx, item.rect.top)
        SOUNDS["magic"].play()
        item.kill()

    def hit_block(self, level, column, row, tile, player):
        position = {"x": column * TILE_WIDTH, "y": row * TILE_HEIGHT}
        if tile == "?":
            level.layout[row][column] = "D"
            level.bump(column, row)
            level.add_coin_pop(position["x"] + 8, position["y"] - 40)
            self.collect_coin(position["x"] + TILE_WIDTH // 2, position["y"])
            self.kill_enemies_on_top(position)
        elif tile == "M":
            level.layout[row][column] = "D"
            level.bump(column, row)
            self.items.add(Item("star", position))
            SOUNDS["magic"].play()
            self.kill_enemies_on_top(position)
        elif tile == "U":
            level.layout[row][column] = "D"
            level.bump(column, row)
            self.items.add(Item("heart", position))
            SOUNDS["magic"].play()
        elif tile == "B":
            if player.has_power:
                level.layout[row][column] = "."
                self.break_tile_particles(level.sprites["B"], position["x"], position["y"])
                self.add_score(POINTS["brick"])
                SOUNDS["disappear"].play()
            else:
                level.bump(column, row)
                SOUNDS["bump"].play()
            self.kill_enemies_on_top(position)
        else:
            SOUNDS["bump"].play()

    def kill_enemies_on_top(self, position):
        above_block = pygame.Rect(position["x"], position["y"] - 12, TILE_WIDTH, 12)
        for enemy in self.enemies:
            if enemy.active and not enemy.fireball_immune and enemy.rect.colliderect(above_block):
                enemy.knock_out()
                self.award_enemy(enemy, enemy.points)

    def explode(self, bomb):
        level = self.level
        player = self.player
        center = pygame.Vector2(bomb.rect.center)
        self.shake = 18
        SOUNDS["hurt"].play()
        SOUNDS["disappear"].play()
        spark_colors = ((255, 220, 90), (255, 140, 50), (255, 90, 60), (70, 60, 70))
        for _ in range(36):
            angle = random.random() * math.tau
            speed = random.uniform(2, 8)
            self.spawn_particle(center.x, center.y, math.cos(angle) * speed, math.sin(angle) * speed, random.randint(18, 34), random.choice(spark_colors), random.randint(5, 9), 0.12)
        first_col = int((center.x - BRICK_BLAST_RADIUS) // TILE_WIDTH)
        last_col = int((center.x + BRICK_BLAST_RADIUS) // TILE_WIDTH)
        first_row = int((center.y - BRICK_BLAST_RADIUS) // TILE_HEIGHT)
        last_row = int((center.y + BRICK_BLAST_RADIUS) // TILE_HEIGHT)
        for row in range(max(0, first_row), min(level.rows - 1, last_row) + 1):
            for column in range(max(0, first_col), min(level.cols - 1, last_col) + 1):
                tile = level.layout[row][column]
                tile_center = pygame.Vector2(column * TILE_WIDTH + TILE_WIDTH / 2, row * TILE_HEIGHT + TILE_HEIGHT / 2)
                if tile in "BC" and tile_center.distance_to(center) <= BRICK_BLAST_RADIUS:
                    level.layout[row][column] = "."
                    self.break_tile_particles(level.sprites[tile], column * TILE_WIDTH, row * TILE_HEIGHT)
                    self.add_score(POINTS["brick"])
        for enemy in list(self.enemies):
            if enemy is bomb or not enemy.active:
                continue
            if pygame.Vector2(enemy.rect.center).distance_to(center) <= EXPLOSION_RADIUS:
                if isinstance(enemy, Bomb):
                    enemy.lit = True
                    enemy.fuse = min(enemy.fuse or 999, 8)
                elif not enemy.fireball_immune:
                    enemy.knock_out()
                    self.award_enemy(enemy, enemy.points)
        if not player.dead and player.flag_state is None:
            offset = pygame.Vector2(player.rect.center) - center
            if offset.length() <= EXPLOSION_RADIUS:
                direction = 1 if offset.x >= 0 else -1
                player.hurt(self, center.x)
                if not player.dead:
                    player.velocity_x = 9 * direction
                    player.velocity_y = -15
                    player.on_ground = False
                    player.air_jumps = 1
                    self.shout("KABOOM!", ORANGE)

    def player_is_stomping(self, target):
        player = self.player
        return player.velocity_y > 0 and player.rect.bottom - player.velocity_y <= target.rect.centery + 6

    def handle_enemy_collisions(self):
        player = self.player
        if player.dead or player.flag_state is not None:
            return
        for enemy in list(self.enemies):
            if not enemy.active or enemy.hidden or not player.rect.colliderect(enemy.rect):
                continue
            if isinstance(enemy, Bomb):
                enemy.ignite()
                continue
            if isinstance(enemy, Snail) and enemy.mode == "shell":
                self.handle_shell_contact(enemy)
                continue
            if player.dash_timer > 0 and not enemy.fireball_immune:
                enemy.knock_out()
                self.award_enemy(enemy, enemy.points)
                continue
            if self.player_is_stomping(enemy) and (enemy.stompable or player.pounding) and not enemy.fireball_immune:
                self.stomp(enemy)
            elif enemy.harmful:
                player.hurt(self, enemy.rect.centerx)

    def stomp(self, enemy):
        player = self.player
        was_pounding = player.pounding
        player.pounding = False
        self.add_jostle(6)
        self.award_enemy(enemy, enemy.points)
        self.popup(random.choice(STOMP_SHOUTS), enemy.rect.centerx, enemy.rect.top - 22, WHITE, 26)
        player.bounce_off(key_down(pygame.K_SPACE, pygame.K_UP, pygame.K_w))
        if was_pounding:
            self.shake = 8
        SOUNDS["bump"].play()
        if isinstance(enemy, Snail):
            enemy.mode = "shell"
            enemy.velocity_x = 0
            enemy.mode_timer = 0
        elif was_pounding and not enemy.stompable:
            enemy.knock_out()
        elif enemy.flying or isinstance(enemy, JumperSlime):
            enemy.knock_out()
        else:
            enemy.squish()

    def handle_shell_contact(self, shell):
        player = self.player
        stomping = self.player_is_stomping(shell)
        held_jump = key_down(pygame.K_SPACE, pygame.K_UP, pygame.K_w)
        if shell.velocity_x == 0:
            direction = 1 if player.rect.centerx < shell.rect.centerx else -1
            shell.velocity_x = KICKED_SHELL_SPEED * direction
            shell.kick_grace = SHELL_KICK_GRACE_FRAMES
            self.add_score(POINTS["kick_shell"])
            self.popup(POINTS["kick_shell"], shell.rect.centerx, shell.rect.top)
            SOUNDS["bump"].play()
            if stomping:
                player.bounce_off(held_jump)
        elif stomping:
            shell.velocity_x = 0
            shell.mode_timer = 0
            player.bounce_off(held_jump)
            SOUNDS["bump"].play()
        elif shell.kick_grace <= 0:
            player.hurt(self, shell.rect.centerx)

    def handle_shells(self):
        for shell in self.enemies:
            if not isinstance(shell, Snail) or not shell.moving_shell or shell.flipped:
                continue
            for other in self.enemies:
                if other is shell or not other.active or other.fireball_immune or other.hidden:
                    continue
                if shell.rect.colliderect(other.rect):
                    if isinstance(other, Bomb):
                        other.ignite()
                        continue
                    other.knock_out()
                    self.award_enemy(other, other.points)

    def handle_fireballs(self):
        for fireball in list(self.fireballs):
            for enemy in self.enemies:
                if not enemy.active or enemy.hidden or not fireball.rect.colliderect(enemy.rect):
                    continue
                if enemy.fireball_immune:
                    self.burst(fireball.rect.centerx, fireball.rect.centery, (200, 200, 200), 4)
                elif isinstance(enemy, Bomb):
                    enemy.ignite()
                else:
                    enemy.knock_out()
                    self.award_enemy(enemy, enemy.points)
                fireball.kill()
                break

    def tick_time(self):
        player = self.player
        if player.dead or player.flag_state is not None:
            return
        self.time_counter += 1
        if self.time_counter >= FPS:
            self.time_counter = 0
            self.time_left -= 1
            if self.time_left <= 0:
                self.time_left = 0
                player.die(self)

    def move_camera(self):
        player = self.player
        if player.dead:
            return
        target = player.rect.centerx - 400
        if target > self.camera_x:
            self.camera_x = target
        self.camera_x = max(0, min(self.camera_x, self.level.width - SCREEN_WIDTH))

    def cursor_world(self):
        mouse_x, mouse_y = pygame.mouse.get_pos()
        return pygame.Vector2(mouse_x + self.camera_x, mouse_y)

    def add_jostle(self, amount):
        player = self.player
        if self.parcel.state == "carried" and not player.dead and player.flag_state is None:
            self.jostle = min(JOSTLE_MAX + 20, self.jostle + amount)

    def parcel_reminder(self):
        if self.parcel_warning <= 0:
            self.shout("NO PARCEL!", RED)
            self.parcel_warning = 120

    def drop_parcel(self):
        self.parcel.drop(self.player)
        self.jostle = JOSTLE_MAX
        self.slowmo = True
        self.slow_frame = 0
        self.slow_timer = 0
        self.parcel_drops += 1
        self.prev_cursor = self.cursor_world()
        SOUNDS["double_jump"].play()

    def end_slowmo(self):
        self.slowmo = False
        self.slow_timer = 0
        if self.parcel.state == "grabbed":
            self.parcel.state = "flying"
            self.parcel.velocity_x = 0.0
            self.parcel.velocity_y = 0.0

    def catch_parcel(self):
        self.parcel.state = "carried"
        self.jostle = JOSTLE_RESET
        self.add_score(CATCH_BONUS)
        self.popup("CAUGHT!", self.player.rect.centerx, self.player.rect.top - 10, GREEN, 32)
        self.shout("NICE CATCH!", GREEN)
        SOUNDS["magic"].play()
        self.end_slowmo()

    def lose_parcel(self, reason):
        player = self.player
        self.parcel_lost += 1
        self.shout("PARCEL LOST!", RED)
        self.popup(reason, player.rect.centerx, player.rect.top - 10, RED, 24)
        SOUNDS["hurt"].play()
        self.shake = 12
        self.end_slowmo()
        self.parcel.state = "carried"
        self.jostle = 0.0
        player.hearts -= 1
        if player.hearts <= 0:
            player.hearts = 0
            player.die(self)

    def check_parcel_lost(self):
        parcel = self.parcel
        if parcel.state in ("carried", "stolen") or self.player.dead:
            return
        level = self.level
        reason = None
        if parcel.rect.top > level.height:
            reason = "fell into the void"
        elif parcel.rect.right < self.camera_x - 10:
            reason = "left behind"
        elif self.chase_x is not None and parcel.rect.centerx < self.chase_x:
            reason = "burned"
        else:
            for column, row, tile in level.tiles_overlapping(parcel.rect):
                if tile == "~" and parcel.rect.bottom > row * TILE_HEIGHT + 12:
                    reason = "melted"
                    break
        if reason:
            self.lose_parcel(reason)

    def update_parcel_tick(self):
        player = self.player
        parcel = self.parcel
        self.parcel_warning = max(0, self.parcel_warning - 1)
        if parcel.state == "stolen":
            self.update_theft()
            return
        self.thief = None
        if parcel.state == "carried":
            if player.dead or player.flag_state is not None:
                return
            if player.ducking and player.on_ground:
                decay = JOSTLE_DECAY_DUCKING
            elif player.on_ground:
                decay = JOSTLE_DECAY_GROUND
            else:
                decay = JOSTLE_DECAY_AIR
            self.jostle = max(0.0, self.jostle - decay)
            if self.jostle >= JOSTLE_MAX:
                self.drop_parcel()
            return
        if not self.slowmo:
            parcel.physics(self.level, PARCEL_GRAVITY)
        if parcel.state == "ground" and not player.dead and player.rect.colliderect(parcel.rect.inflate(12, 12)):
            parcel.state = "carried"
            self.jostle = 20.0
            self.popup("GOT IT", player.rect.centerx, player.rect.top - 10, GREEN, 26)
            SOUNDS["magic"].play()
            return
        if parcel.state == "ground":
            self.thief = self.find_thief()
            if self.thief is not None and self.thief.rect.colliderect(parcel.rect):
                self.start_theft(self.thief)
                return
        self.check_parcel_lost()

    def find_thief(self):
        parcel_center = pygame.Vector2(self.parcel.rect.center)
        best_enemy = None
        best_distance = PARCEL_THIEF_RANGE
        for enemy in self.enemies:
            if not enemy.active or enemy.hidden or not enemy.steals:
                continue
            if not enemy.flying and abs(enemy.rect.bottom - self.parcel.rect.bottom) > PARCEL_THIEF_HEIGHT:
                continue
            distance = pygame.Vector2(enemy.rect.center).distance_to(parcel_center)
            if distance < best_distance:
                best_enemy = enemy
                best_distance = distance
        return best_enemy

    def start_theft(self, enemy):
        self.parcel.state = "stolen"
        self.thief = enemy
        enemy.begin_ascent()
        self.shake = 10
        self.shout("STOLEN!", RED)
        SOUNDS["disappear"].play()

    def update_theft(self):
        thief = self.thief
        parcel = self.parcel
        if thief is None or not thief.alive() or thief.rect.bottom < -40:
            self.slowmo = False
            self.death_quip = random.choice(THEFT_QUIPS)
            self.state = "gameover"
            self.result_timer = 0
            return
        parcel.rect.midbottom = (thief.rect.centerx, thief.rect.top + 6)
        parcel.sync_float()

    def update_parcel_realtime(self):
        parcel = self.parcel
        player = self.player
        cursor = self.cursor_world()
        pressed = pygame.mouse.get_pressed()[0]
        timed_out = self.slow_timer >= SLOW_MAX_FRAMES
        if parcel.state == "grabbed":
            if pressed and not timed_out:
                parcel.follow(cursor)
                close_to_player = pygame.Vector2(parcel.rect.center).distance_to(player.rect.center) <= PARCEL_CATCH_RADIUS
                if parcel.age >= 12 and close_to_player:
                    self.catch_parcel()
                    return
            else:
                cursor_delta = cursor - self.prev_cursor
                parcel.velocity_x = max(-6.0, min(6.0, cursor_delta.x * 0.5))
                parcel.velocity_y = max(-6.0, min(6.0, cursor_delta.y * 0.5))
                parcel.state = "flying"
        elif parcel.state == "flying":
            close_to_cursor = pygame.Vector2(parcel.rect.center).distance_to(cursor) <= PARCEL_GRAB_RADIUS
            if pressed and not timed_out and close_to_cursor:
                parcel.state = "grabbed"
            else:
                parcel.physics(self.level, PARCEL_SLOW_GRAVITY)
        self.prev_cursor = cursor
        if parcel.state == "ground" or timed_out:
            self.end_slowmo()
        self.check_parcel_lost()

    def update_slowmo(self):
        self.slow_frame += 1
        self.slow_timer += 1
        if self.player.dead:
            self.end_slowmo()
            self.update_play()
            return
        self.update_parcel_realtime()
        if self.slowmo and self.slow_frame % SLOW_FACTOR == 0:
            self.update_play()

    def update_chase(self):
        if self.chase_x is None:
            return
        player = self.player
        self.chase_x += CHASE_SPEED
        if self.frame % 20 == 0:
            self.shake = max(self.shake, 3)
        flame_colors = ((255, 140, 50), (255, 210, 80), (255, 80, 60))
        for _ in range(2):
            self.spawn_particle(self.chase_x + random.uniform(-6, 6), random.uniform(0, SCREEN_HEIGHT), random.uniform(0.5, 3), random.uniform(-3, 0), 24, random.choice(flame_colors), random.randint(3, 6), -0.05)
        for enemy in list(self.enemies):
            if enemy.rect.centerx < self.chase_x and not enemy.flipped:
                enemy.velocity_x = 0
                enemy.knock_out()
        if not player.dead and player.flag_state is None and player.rect.centerx < self.chase_x:
            self.shout("TOO SLOW!", RED)
            player.die(self)

    def update_effects(self):
        for particle in self.particles[:]:
            particle.update()
            if particle.life <= 0:
                self.particles.remove(particle)
        for popup in self.popups[:]:
            popup.update()
            if popup.life <= 0:
                self.popups.remove(popup)
        for shout in self.shouts[:]:
            shout["life"] -= 1
            if shout["life"] <= 0:
                self.shouts.remove(shout)
        if self.shake > 0:
            self.shake -= 1

    def update_play(self):
        self.frame += 1
        level = self.level
        player = self.player
        level.update(self)
        player.update(level, self)
        self.move_camera()
        self.enemies.update(level, self)
        self.items.update(level, self)
        self.fireballs.update(level, self)
        self.handle_shells()
        self.handle_fireballs()
        self.handle_enemy_collisions()
        self.update_chase()
        self.tick_time()
        self.update_parcel_tick()
        if self.combo_timer > 0:
            self.combo_timer -= 1
            if self.combo_timer == 0:
                self.combo = 0
        self.update_effects()
        for enemy in list(self.enemies):
            if enemy.rect.right < self.camera_x - 300 and not enemy.ascending:
                enemy.kill()
        if player.dead and player.death_timer > DEATH_FRAMES:
            player.lives -= 1
            self.state = "intro" if player.lives > 0 else "gameover"
            self.intro_timer = 0
            self.result_timer = 0
            if player.lives > 0:
                self.load_level()
        elif player.flag_state == "done":
            self.state = "tally"
            self.tally_timer = 0
            self.tally_bonus = 0

    def update_tally(self):
        self.tally_timer += 1
        if self.time_left > 0 and self.tally_timer > 30:
            step = min(self.time_left, 2)
            self.time_left -= step
            self.add_score(POINTS["time_second"] * step)
            self.tally_bonus += POINTS["time_second"] * step
            if self.tally_timer % 4 == 0:
                SOUNDS["coin"].play()
        elif self.time_left == 0:
            self.result_timer += 1

    def rank(self):
        gem_ratio = self.gems / max(1, self.level.total_gems)
        combo_ratio = min(1, self.best_combo / 10)
        score_ratio = min(1, self.score / 60000)
        no_drops_bonus = 0.1 if self.parcel_drops == 0 else 0
        total = gem_ratio * 0.4 + combo_ratio * 0.3 + score_ratio * 0.3 + no_drops_bonus
        if total > 0.75:
            return "S"
        if total > 0.55:
            return "A"
        if total > 0.35:
            return "B"
        return "C"

    def draw_chase_wall(self):
        if self.chase_x is None:
            return
        world = self.world
        wall_x = int(self.chase_x - self.camera_x)
        if wall_x < -60:
            return
        pygame.draw.rect(world, (34, 8, 22), (0, 0, max(0, wall_x - 18), SCREEN_HEIGHT))
        lava = pygame.transform.rotate(self.level.lava, 90)
        for y in range(0, SCREEN_HEIGHT, TILE_HEIGHT):
            wobble = math.sin(self.frame * 0.2 + y * 0.1) * 5
            world.blit(lava, (wall_x - TILE_WIDTH + wobble, y))
        flame = tile_image("fireball", (48, 48))
        for y in range(0, SCREEN_HEIGHT, 70):
            world.blit(flame, (wall_x - 8 + math.sin(self.frame * 0.3 + y) * 6, y + math.cos(self.frame * 0.25 + y) * 8))

    def draw_world(self):
        world = self.world
        level = self.level
        player = self.player
        self.backdrop.draw(world, self.camera_x, self.frame)
        level.draw_back(world, self.camera_x, self.frame)
        level.draw_front(world, self.camera_x, self.frame)
        for item in self.items:
            item.draw(world, self.camera_x)
        for enemy in self.enemies:
            enemy.draw(world, self.camera_x)
        player.draw(world, self.camera_x, self.frame, self.parcel.state == "carried", self.jostle)
        self.parcel.draw(world, self.camera_x, self.frame, self.slowmo)
        for fireball in self.fireballs:
            fireball.draw(world, self.camera_x)
        for particle in self.particles:
            particle.draw(world, self.camera_x)
        self.draw_chase_wall()
        for popup in self.popups:
            popup.draw(world, self.camera_x)
        level.draw_signs(world, self.camera_x, player.rect)

    def present_world(self):
        offset = (0, 0)
        if self.shake > 0:
            offset = (random.randint(-4, 4), random.randint(-4, 4))
        screen.fill(BLACK)
        screen.blit(self.world, offset)

    def draw_shouts(self):
        for shout in self.shouts:
            progress = 1 - shout["life"] / 70
            size = int(60 + 30 * min(1, progress * 5))
            y = 180 - int(progress * 30)
            tilt = math.sin(progress * 14) * 4
            image = pygame.transform.rotate(get_font(size, True).render(shout["text"], True, shout["color"]), tilt)
            outline = pygame.transform.rotate(get_font(size, True).render(shout["text"], True, INK), tilt)
            rect = image.get_rect(center=(SCREEN_WIDTH // 2, y))
            for outline_x, outline_y in ((-3, 0), (3, 0), (0, -3), (0, 3), (3, 3)):
                screen.blit(outline, rect.move(outline_x, outline_y))
            screen.blit(image, rect)

    def draw_hud(self):
        player = self.player
        zone_column = min(self.level.cols - 1, max(0, (self.camera_x + 400) // TILE_WIDTH))
        zone = self.level.zone_at(zone_column)
        accent = zone["accent"]
        for index in range(MAX_HEARTS):
            name = "hud_heart" if index < player.hearts else "hud_heart_empty"
            screen.blit(tile_image(name, (26, 26)), (12 + index * 28, 8))
        screen.blit(tile_image("hud_player_" + player.color, (22, 22)), (14, 38))
        draw_text(screen, f"x{player.lives}", 24, (40, 40))
        if player.has_power:
            screen.blit(tile_image("star", (22, 22)), (80, 38))
        screen.blit(tile_image("hud_coin", (22, 22)), (14, 64))
        draw_text(screen, f"{self.coins:02d}", 24, (40, 66))
        screen.blit(tile_image("gem_blue", (22, 22)), (14, 88))
        draw_text(screen, f"{self.gems}/{self.level.total_gems}", 24, (40, 90))
        draw_text(screen, f"{self.score:07d}", 36, (SCREEN_WIDTH // 2, 8), WHITE, "midtop", bold=True)
        draw_text(screen, "SCORE", 18, (SCREEN_WIDTH // 2, 36), (255, 235, 150), "midtop")
        time_urgent = self.time_left <= 30
        draw_text(screen, f"{self.time_left:03d}", 40, (SCREEN_WIDTH - 14, 8), RED if time_urgent else WHITE, "topright", bold=True)
        draw_text(screen, "TIME", 18, (SCREEN_WIDTH - 14, 36), (255, 235, 150), "topright")
        dash_ready = 1 - player.dash_cooldown / DASH_COOLDOWN
        pygame.draw.rect(screen, (60, 52, 90), (SCREEN_WIDTH - 114, 56, 100, 5), border_radius=3)
        pygame.draw.rect(screen, CYAN if dash_ready >= 1 else (110, 130, 180), (SCREEN_WIDTH - 114, 56, int(100 * dash_ready), 5), border_radius=3)
        draw_text(screen, zone["name"], 22, (SCREEN_WIDTH - 14, SCREEN_HEIGHT - 40), accent, "topright", bold=True)
        draw_text(screen, f"ROUTE {ROUTE_NAME}", 20, (SCREEN_WIDTH - 14, SCREEN_HEIGHT - 12), WHITE, "bottomright")
        self.draw_parcel_gauge()
        if self.combo >= 2:
            bounce = int(math.sin(self.frame * 0.4) * 2)
            combo_top = 64 + bounce
            draw_text(screen, f"COMBO x{self.combo}", 30, (SCREEN_WIDTH // 2, combo_top), ORANGE, "midtop", bold=True)
            combo_bar_width = int(130 * self.combo_timer / COMBO_FRAMES)
            pygame.draw.rect(screen, YELLOW, (SCREEN_WIDTH // 2 - 65, combo_top + 30, combo_bar_width, 4), border_radius=2)
        self.draw_shouts()

    def draw_parcel_gauge(self):
        ratio = min(1.0, self.jostle / JOSTLE_MAX)
        carried = self.parcel.state == "carried"
        x, y = 14, SCREEN_HEIGHT - 50
        if carried and ratio > 0.6:
            x += int(random.uniform(-1, 1) * ratio * 3)
            y += int(random.uniform(-1, 1) * ratio * 3)
        screen.blit(tile_image("block_strong_exclamation", (30, 30)), (x, y + 8))
        if carried:
            draw_text(screen, "PARCEL", 18, (x + 38, y + 4), WHITE)
            bar = pygame.Rect(x + 38, y + 26, 136, 12)
            pygame.draw.rect(screen, INK, bar.inflate(4, 4), border_radius=8)
            pygame.draw.rect(screen, (60, 52, 90), bar, border_radius=6)
            fill = bar.copy()
            fill.width = int(bar.width * ratio)
            if fill.width > 0:
                pygame.draw.rect(screen, lerp_color(GREEN, RED, ratio), fill, border_radius=6)
        else:
            if self.parcel.state == "stolen":
                label = "STOLEN!"
            elif self.parcel.state in ("flying", "grabbed"):
                label = "IN THE AIR!"
            else:
                label = "ON THE GROUND!"
            color = RED if (self.frame // 8) % 2 == 0 else YELLOW
            draw_text(screen, label, 22, (x + 38, y + 17), color, bold=True)

    def draw_slowmo_ui(self):
        draw_text(screen, "CATCH IT!", 54, (SCREEN_WIDTH // 2, 100), YELLOW, "midtop", bold=True)
        draw_text(screen, "click the parcel, drag it onto your courier", 24, (SCREEN_WIDTH // 2, 150), WHITE, "midtop")
        time_left = max(0.0, 1 - self.slow_timer / SLOW_MAX_FRAMES)
        bar = pygame.Rect(0, 0, 240, 10)
        bar.midtop = (SCREEN_WIDTH // 2, 180)
        pygame.draw.rect(screen, INK, bar.inflate(4, 4), border_radius=6)
        pygame.draw.rect(screen, CYAN, (bar.x, bar.y, int(bar.width * time_left), bar.height), border_radius=5)
        cursor_position = pygame.mouse.get_pos()
        pressed = pygame.mouse.get_pressed()[0]
        cursor_color = YELLOW if pressed else WHITE
        pygame.draw.circle(screen, cursor_color, cursor_position, 20 if pressed else 16, 3)
        pygame.draw.circle(screen, cursor_color, cursor_position, 3)

    def draw_title(self, center):
        title_colors = (YELLOW, ORANGE, PINK, CYAN)
        font = get_font(112, True)
        letter_widths = [font.size(char)[0] for char in GAME_TITLE]
        total_width = sum(letter_widths) + 4 * (len(GAME_TITLE) - 1)
        title_surface = pygame.Surface((total_width + 40, 150), pygame.SRCALPHA)
        letter_x = 20
        for index, char in enumerate(GAME_TITLE):
            if char == " ":
                letter_x += letter_widths[index] + 4
                continue
            glyph = font.render(char, True, title_colors[index % len(title_colors)])
            shade = font.render(char, True, INK)
            glyph_surface = pygame.Surface((glyph.get_width() + 10, glyph.get_height() + 10), pygame.SRCALPHA)
            for shade_x, shade_y in ((0, 5), (5, 5), (5, 0), (0, 0), (2, 8)):
                glyph_surface.blit(shade, (shade_x, shade_y))
            glyph_surface.blit(glyph, (2, 2))
            title_surface.blit(glyph_surface, (letter_x, 20))
            letter_x += letter_widths[index] + 4
        title_surface = pygame.transform.rotate(title_surface, 3)
        screen.blit(title_surface, title_surface.get_rect(center=center))

    def draw_menu_scene(self, time):
        # returns how much the title and the menu planks shake after the courier lands
        level = self.level
        self.backdrop.draw(self.world, time * 1.2, time, force_zone=0)
        for column in range(21):
            self.world.blit(level.terrain["purple"]["top"], (column * TILE_WIDTH, 12 * TILE_HEIGHT))
            self.world.blit(level.terrain["purple"]["center"], (column * TILE_WIDTH, 13 * TILE_HEIGHT))
        for column, name in ((2, "t"), (5, "x"), (17, "t"), (13, "y")):
            sprite = level.torch[int(time * 0.12) % 2] if name == "t" else level.sprites[name]
            self.world.blit(sprite, (column * TILE_WIDTH, 11 * TILE_HEIGHT))
        run_x = (time * 3.4) % (SCREEN_WIDTH + 500) - 250
        hero = load_player_frames(PLAYER_COLORS[self.color_index])
        phase = time % MENU_EVENT_FRAMES
        hop = math.sin(math.pi * phase / MENU_JUMP_FRAMES) * 90 if phase < MENU_JUMP_FRAMES else 0
        since_landing = phase - MENU_JUMP_FRAMES
        shake_x = 0
        shake_y = 0
        if phase == MENU_JUMP_FRAMES:
            SOUNDS["bump"].play()
        if 0 <= since_landing < MENU_SHAKE_FRAMES:
            amplitude = 9 * (1 - since_landing / MENU_SHAKE_FRAMES)
            shake_x = random.uniform(-amplitude, amplitude)
            shake_y = random.uniform(-amplitude, amplitude)
        walk_frame = "walk_a" if (time // 6) % 2 == 0 else "walk_b"
        hero_frame = hero[walk_frame]["right"] if hop < 1 else hero["jump"]["right"]
        self.world.blit(hero_frame, (run_x, 12 * TILE_HEIGHT - 64 - hop))
        parcel_image = tile_image("block_strong_exclamation", (16, 16))
        self.world.blit(parcel_image, (run_x + 4, 12 * TILE_HEIGHT - 40 - hop))
        saw_image = load_image("Enemies", "saw_a", (56, 56))
        self.world.blit(pygame.transform.rotate(saw_image, -time * 14 % 360), (run_x - 210, 12 * TILE_HEIGHT - 56))
        chasers = (("slime_normal_walk_a", -330), ("slime_block_jump", -400), ("slime_spike_walk_a", -470))
        for index, (name, offset) in enumerate(chasers):
            hop_height = abs(math.sin(time * 0.07 + index)) * 30
            self.world.blit(load_image("Enemies", name, (40, 40)), (run_x + offset, 12 * TILE_HEIGHT - 40 - hop_height))
        bee_image = load_image("Enemies", "bee_a" if (time // 8) % 2 == 0 else "bee_b", (44, 44))
        self.world.blit(bee_image, (run_x - 120, 360 + math.sin(time * 0.1) * 24))
        self.present_world()
        return shake_x, shake_y

    def draw_help_panel(self):
        panel = pygame.Rect(0, 0, 560, 305)
        panel.center = (SCREEN_WIDTH // 2, 305)
        pygame.draw.rect(screen, INK, panel, border_radius=14)
        pygame.draw.rect(screen, YELLOW, panel, 3, border_radius=14)
        draw_text(screen, "HOW TO PANIC", 40, (panel.centerx, panel.top + 14), YELLOW, "midtop", bold=True)
        help_lines = [
            ("ARROWS / WASD", "run"),
            ("SPACE", "jump (again in the air)"),
            ("SPACE on a wall", "wall jump"),
            ("SHIFT", "dash (kills things)"),
            ("DOWN in the air", "ground pound"),
            ("X", "fireball (from ! blocks)"),
            ("MOUSE drag", "catch a dropped parcel"),
            ("ESC", "pause"),
        ]
        for index, (keys, text) in enumerate(help_lines):
            draw_text(screen, keys, 26, (panel.left + 30, panel.top + 62 + index * 28), CYAN, bold=True)
            draw_text(screen, text, 26, (panel.left + 250, panel.top + 62 + index * 28), WHITE)
        draw_text(screen, "press any key", 22, (panel.centerx, panel.bottom - 12), (200, 190, 220), "midbottom")

    def draw_menu(self):
        self.menu_time += 1
        time = self.menu_time
        shake_x, shake_y = self.draw_menu_scene(time)
        self.draw_title((SCREEN_WIDTH // 2 - 20 + shake_x, 118 + shake_y))
        draw_text(screen, "a very rude delivery service", 30, (SCREEN_WIDTH // 2 - 10 + shake_x, 212 + shake_y), (255, 220, 240), "center", bold=True)
        labels = ["START DELIVERY", f"COURIER: {PLAYER_NAMES[PLAYER_COLORS[self.color_index]]}", "HOW TO PANIC", "QUIT"]
        for index, label in enumerate(labels):
            selected = index == self.menu_selected
            plank = pygame.Rect(0, 0, 330 if selected else 290, 44)
            plank.center = (SCREEN_WIDTH // 2 - 10 + shake_x, 262 + index * 52 + shake_y)
            pygame.draw.rect(screen, (170, 90, 50) if selected else (92, 54, 40), plank, border_radius=8)
            pygame.draw.rect(screen, INK, plank, 3, border_radius=8)
            if selected:
                pygame.draw.rect(screen, YELLOW, plank.inflate(-8, -8), 2, border_radius=6)
                icon = tile_image("hud_player_" + PLAYER_COLORS[self.color_index], (36, 36))
                screen.blit(icon, (plank.left - 46, plank.centery - 18))
            draw_text(screen, label, 32, plank.center, WHITE if selected else (230, 205, 190), "center", bold=True)
            if index == 1 and selected:
                draw_text(screen, "<", 34, (plank.left + 14, plank.centery), YELLOW, "midleft", bold=True)
                draw_text(screen, ">", 34, (plank.right - 14, plank.centery), YELLOW, "midright", bold=True)
        if self.menu_help:
            self.draw_help_panel()

    def draw_intro(self):
        screen.fill((14, 8, 24))
        draw_text(screen, f"ROUTE {ROUTE_NAME}", 34, (SCREEN_WIDTH // 2, 140), (255, 220, 240), "center", bold=True)
        draw_text(screen, "PARCEL PEAK", 84, (SCREEN_WIDTH // 2, 205), YELLOW, "center", bold=True)
        courier_image = pygame.transform.scale(self.player.frames["front"]["right"], (96, 96))
        screen.blit(courier_image, courier_image.get_rect(center=(330, 320)))
        draw_text(screen, f"x   {self.player.lives}", 60, (390, 322), WHITE, "midleft", bold=True)
        quip = self.death_quip if self.player.lives < START_LIVES or self.checkpoint else self.intro_quip
        draw_text(screen, quip, 30, (SCREEN_WIDTH // 2, 410), (255, 220, 240), "center")
        if self.checkpoint:
            draw_text(screen, "CHECKPOINT REACHED", 26, (SCREEN_WIDTH // 2, 450), GREEN, "center")
        draw_text(screen, f"SCORE {self.score:07d}", 28, (SCREEN_WIDTH // 2, 500), (255, 235, 150), "center")

    def draw_gameover(self):
        screen.fill((14, 8, 24))
        draw_text(screen, "PARCEL LOST", 90, (SCREEN_WIDTH // 2, 200), RED, "center", bold=True)
        draw_text(screen, self.death_quip, 34, (SCREEN_WIDTH // 2, 270), (255, 220, 240), "center")
        draw_text(screen, f"FINAL SCORE {self.score:07d}", 36, (SCREEN_WIDTH // 2, 330), WHITE, "center")
        if (self.result_timer // 30) % 2 == 0:
            draw_text(screen, "PRESS ENTER", 30, (SCREEN_WIDTH // 2, 410), (255, 235, 150), "center")

    def draw_pause(self):
        screen.blit(self.pause_background, (0, 0))
        overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        overlay.fill((10, 4, 24, 170))
        screen.blit(overlay, (0, 0))
        draw_text(screen, "TAKING A BREAK", 70, (SCREEN_WIDTH // 2, 170), YELLOW, "center", bold=True)
        for index, label in enumerate(("CONTINUE", "GIVE UP")):
            selected = index == self.pause_selected
            text_rect = draw_text(screen, label, 52 if selected else 40, (SCREEN_WIDTH // 2, 260 + index * 80), WHITE, "center", bold=True)
            if selected:
                screen.blit(load_icon("arrow_right", (40, 40)), (text_rect.left - 56, text_rect.centery - 20))

    def draw_tally(self):
        self.present_world()
        self.draw_hud()
        panel = pygame.Rect(0, 0, 540, 470)
        panel.center = (SCREEN_WIDTH // 2, 316)
        pygame.draw.rect(screen, INK, panel, border_radius=16)
        pygame.draw.rect(screen, YELLOW, panel, 3, border_radius=16)
        draw_text(screen, "PARCEL DELIVERED!", 56, (SCREEN_WIDTH // 2, panel.top + 16), YELLOW, "midtop", bold=True)
        rows = [
            ("Coins", f"{self.coins}"),
            ("Gems", f"{self.gems} / {self.level.total_gems}"),
            ("Things squished", f"{self.kills}"),
            ("Best combo", f"x{self.best_combo}"),
            ("Parcel drops", f"{self.parcel_drops}"),
            ("Time bonus", f"+{self.tally_bonus}"),
            ("Score", f"{self.score:07d}"),
        ]
        for index, (label, value) in enumerate(rows):
            row_y = panel.top + 76 + index * 33
            draw_text(screen, label, 30, (panel.left + 40, row_y), WHITE)
            draw_text(screen, value, 30, (panel.right - 40, row_y), YELLOW, "topright")
        if self.time_left == 0:
            rank = self.rank()
            draw_text(screen, f"RANK {rank}", 52, (SCREEN_WIDTH // 2, panel.top + 318), GREEN, "midtop", bold=True)
            draw_text(screen, RANKS[rank], 26, (SCREEN_WIDTH // 2, panel.top + 370), (255, 220, 240), "midtop")
            if (self.result_timer // 30) % 2 == 0:
                draw_text(screen, "ENTER: again    ESC: menu", 22, (SCREEN_WIDTH // 2, panel.bottom - 10), WHITE, "midbottom")

    def start_pause(self):
        self.pause_background = screen.copy()
        self.pause_selected = 0
        self.state = "paused"
        SOUNDS["select"].play()

    def activate_menu_item(self):
        SOUNDS["select"].play()
        if self.menu_selected == 0:
            self.player.set_color(PLAYER_COLORS[self.color_index])
            self.start_new_game()
        elif self.menu_selected == 1:
            self.color_index = (self.color_index + 1) % len(PLAYER_COLORS)
        elif self.menu_selected == 2:
            self.menu_help = True
        else:
            pygame.quit()
            sys.exit()

    def handle_menu_key(self, key):
        if self.menu_help:
            self.menu_help = False
            return
        if key in (pygame.K_UP, pygame.K_w):
            self.menu_selected = (self.menu_selected - 1) % 4
            SOUNDS["select"].play()
        elif key in (pygame.K_DOWN, pygame.K_s):
            self.menu_selected = (self.menu_selected + 1) % 4
            SOUNDS["select"].play()
        elif key in (pygame.K_LEFT, pygame.K_a):
            self.color_index = (self.color_index - 1) % len(PLAYER_COLORS)
            self.menu_selected = 1
            SOUNDS["select"].play()
        elif key in (pygame.K_RIGHT, pygame.K_d):
            self.color_index = (self.color_index + 1) % len(PLAYER_COLORS)
            self.menu_selected = 1
            SOUNDS["select"].play()
        elif key in (pygame.K_RETURN, pygame.K_SPACE):
            self.activate_menu_item()

    def handle_play_key(self, key):
        player = self.player
        if key in (pygame.K_ESCAPE, pygame.K_p):
            self.start_pause()
        elif key in (pygame.K_SPACE, pygame.K_UP, pygame.K_w):
            player.queue_jump()
        elif key in (pygame.K_LSHIFT, pygame.K_RSHIFT, pygame.K_c):
            player.queue_dash(self)
        elif key in (pygame.K_DOWN, pygame.K_s):
            player.queue_pound(self)
        elif key in (pygame.K_x, pygame.K_z):
            player.shoot(self)

    def handle_pause_key(self, key):
        if key in (pygame.K_ESCAPE, pygame.K_p):
            self.state = "play"
        elif key in (pygame.K_UP, pygame.K_DOWN, pygame.K_w, pygame.K_s):
            self.pause_selected = 1 - self.pause_selected
            SOUNDS["select"].play()
        elif key in (pygame.K_RETURN, pygame.K_SPACE):
            SOUNDS["select"].play()
            if self.pause_selected == 0:
                self.state = "play"
            else:
                self.state = "menu"

    def handle_key(self, key):
        if self.state == "menu":
            self.handle_menu_key(key)
        elif self.state == "intro":
            if key in (pygame.K_RETURN, pygame.K_SPACE):
                self.intro_timer = LEVEL_INTRO_FRAMES
        elif self.state == "play":
            self.handle_play_key(key)
        elif self.state == "paused":
            self.handle_pause_key(key)
        elif self.state == "gameover":
            if key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_ESCAPE):
                self.state = "menu"
        elif self.state == "tally":
            if self.time_left == 0:
                if key == pygame.K_RETURN:
                    self.start_new_game()
                elif key == pygame.K_ESCAPE:
                    self.state = "menu"

    def handle_key_up(self, key):
        if self.state == "play" and key in (pygame.K_SPACE, pygame.K_UP, pygame.K_w):
            self.player.release_jump()

    def update(self):
        if self.state == "play":
            if self.slowmo:
                self.update_slowmo()
            else:
                self.update_play()
        elif self.state == "intro":
            self.intro_timer += 1
            if self.intro_timer >= LEVEL_INTRO_FRAMES:
                self.state = "play"
        elif self.state == "tally":
            self.update_tally()
        elif self.state == "gameover":
            self.result_timer += 1

    def draw(self):
        if self.state == "menu":
            self.draw_menu()
        elif self.state == "intro":
            self.draw_intro()
        elif self.state == "gameover":
            self.draw_gameover()
        elif self.state == "paused":
            self.draw_pause()
        elif self.state == "tally":
            self.draw_world()
            self.draw_tally()
        else:
            self.draw_world()
            self.present_world()
            if self.slowmo:
                screen.blit(self.vignette, (0, 0))
            self.draw_hud()
            if self.slowmo:
                self.draw_slowmo_ui()


def main():
    game = Game()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                game.handle_key(event.key)
            if event.type == pygame.KEYUP:
                game.handle_key_up(event.key)
        game.update()
        game.draw()
        pygame.display.update()
        clock.tick(FPS)


if __name__ == "__main__":
    main()