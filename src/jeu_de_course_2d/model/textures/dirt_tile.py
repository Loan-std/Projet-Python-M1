from model.textures.tile import Tile


class DirtTile(Tile):
    COLOR = (150, 100, 60)
    BORDER_COLOR = (110, 70, 40)
    TRACTION = 0.6
    ACCELERATION_FACTOR = 0.7
    DRIFT_SPEED = 4
    DRIFT_FRICTION = 0.02