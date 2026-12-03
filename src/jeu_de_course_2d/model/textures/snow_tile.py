from model.textures.tile import Tile


class SnowTile(Tile):

    COLOR = (240, 240, 240)
    BORDER_COLOR = (210, 210, 210)
    TRACTION = 0.5
    ACCELERATION_MULTIPLIER = 0.1
    SPEED_MULTIPLIER = 0.8
    STEERING = 0.6