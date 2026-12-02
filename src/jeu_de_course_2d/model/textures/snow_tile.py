from model.textures.tile import Tile


class SnowTile(Tile):

    COLOR = (240, 240, 240)
    BORDER_COLOR = (210, 210, 210)
    TRACTION = 0.4
    ACCELERATION_FACTOR = 0.65
    DRIFT_SPEED = 4
    DRIFT_FRICTION = 0.025
    SPEED_MULTIPLIER = 0.95
    STEERING = 0.8