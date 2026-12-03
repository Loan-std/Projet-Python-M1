from model.textures.tile import Tile


class GrassTile(Tile):

    COLOR = (50, 160, 50)
    BORDER_COLOR = (30, 120, 30)
    TRACTION = 0.3
    ACCELERATION_MULTIPLIER = 0.1
    SPEED_MULTIPLIER = 0.96
    STEERING = 0.8