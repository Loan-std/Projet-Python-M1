from model.textures.tile import Tile


class DirtTile(Tile):

    COLOR = (150, 100, 60)
    BORDER_COLOR = (110, 70, 40)
    TRACTION = 0.4
    ACCELERATION_MULTIPLIER = 0.3
    SPEED_MULTIPLIER = 0.6
    STEERING = 0.8
