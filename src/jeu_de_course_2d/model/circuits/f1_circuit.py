from model.circuits.circuit_template import CircuitTemplate
from model.textures.road_tile import RoadTile
from model.textures.grass_tile import GrassTile
from model.textures.dirt_tile import DirtTile
from model.textures.void_tile import VoidTile
from model.textures.ice_tile import IceTile


class F1Circuit(CircuitTemplate):
    """
    Circuit de type Formule 1.

    Légende :
        R = Route
        G = Herbe
        D = Terre
        V = Vide

    Le layout est automatiquement transformé en grille grâce
    à la méthode create() héritée de CircuitTemplate.
    """

    START_POSITIONS = ((7, 2), (7, 4))
    START_ANGLE = 90.0
    CHECKPOINT_POSITIONS = ((7, 20),)
    CHECKPOINT_ANGLES = {(7, 20): -90.0}
    FINISH_POSITION = (7, 2)
    FINISH_LINE = tuple((9, row) for row in range(1, 6))
    CHECKPOINT_LINES = (
        tuple((col, 12) for col in range(26, 31)),
        tuple((col, 16) for col in range(10, 15)),
    )
    CHECKPOINT_LINE_ANGLES = (180.0, 180.0)
    REQUIRED_LAPS = 3
    BOOST_DIRECTIONS = {
        **{(16, row): "right" for row in range(1, 6)},
        **{(col, 8): "down" for col in range(26, 31)},
        **{(19, row): "left" for row in range(9, 14)},
        **{(col, 16): "up" for col in range(1, 6)},
    }
    BOOST_POSITIONS = tuple(BOOST_DIRECTIONS)
    ITEM_BOX_POSITIONS = ((21,1), (21,3), (21,5),(16,9),(16,11),(16,13)) #case = (colonne, ligne), ici une case sur 2 d'item, tuple car ne change jamais pendant la partie

    @property
    def layout(self):
        return [
            "GDVGGGGGGGGGGGGGGGGGGGGGGGGGGGGG",
            "GRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRG",
            "GRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRG",
            "GRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRG",
            "GRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRG",
            "GRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRG",
            "GRRRRRGGGGGGGGGGGGGGGGGGGGRRRRRG",
            "GRRRRRGGGGGGGGGGGGGGGGGGGGRRRRRG",
            "GRRRRRGGGGGGGGGGGGGGGGGGGGRRRRRG",
            "GRRRRRGGGGRRRRRRRRRRRRRRGGRRRRRG",
            "GRRRRRGGGGRRRRRRRRRRRRRRGGRRRRRG",
            "GRRRRRGGGGRRRRRRRRRRRRRRGGRRRRRG",
            "GRRRRRGGGGRRRRRRRRRRRRRRGGRRRRRG",
            "GRRRRRGGGGRRRRRRRRRRRRRRGGRRRRRG",
            "GRRRRRGGGGRRRRRGGGGRRRRRGGRRRRRG",
            "GRRRRRGGGGRRRRRGGGGRRRRRGGRRRRRG",
            "GRRRRRGGGGRRRRRGGGGRRRRRGGRRRRRG",
            "GRRRRRGGGGRRRRRGGGGRRRRRGGRRRRRG",
            "GRRRRRRRRRRRRRRGGGGRRRRRRRRRRRRG",
            "GRRRRRRRRRRRRRRGGGGRRRRRRRRRRRRG",
            "GRRRRRRRRRRRRRRGGGGRRRRRRRRRRRRG",
            "GRRRRRRRRRRRRRRGGGGRRRRRRRRRRRRG",
            "GRRRRRRRRRRRRRRGGGGRRRRRRRRRRRRG",
            "GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG",
        ]

    def get_tile(self, character, col, row):

        if character == "R":
            if 1 <= row <= 5 and 10 <= col <= 23:
                return DirtTile(col, row)

            if 8 <= row <= 15 and 26 <= col <= 30:
                return IceTile(col, row)

            return RoadTile(col, row)

        if character == "I":
            return IceTile(col, row)

        if character == "D":
            return DirtTile(col, row)

        if character == "V":
            return VoidTile(col, row)

        return GrassTile(col, row)