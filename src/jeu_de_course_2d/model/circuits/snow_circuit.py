from model.circuits.circuit_template import CircuitTemplate
from model.textures.road_tile import RoadTile
from model.textures.snow_tile import SnowTile
from model.textures.ice_tile import IceTile
from model.textures.grass_tile import GrassTile
from model.textures.void_tile import VoidTile


class SnowCircuit(CircuitTemplate):
    """
    Circuit de type Hivernale.

    Légende :
        R = Route
        N = Neige
        I = Glace

    Le layout est automatiquement transformé en grille grâce
    à la méthode create() héritée de CircuitTemplate.
    """

    START_POSITIONS = ((7, 2), (7, 4))
    START_ANGLE = 90.0
    CHECKPOINT_POSITIONS = ((12, 16),)
    CHECKPOINT_ANGLES = {(12, 16): 0.0}
    FINISH_POSITION = (7, 1)
    FINISH_LINE = tuple((9, row) for row in range(1, 6))
    CHECKPOINT_LINES = (
        tuple((col, 12) for col in range(26, 31)),
        tuple((col, 16) for col in range(10, 15)),
    )
    CHECKPOINT_LINE_ANGLES = (180.0, 0.0)
    REQUIRED_LAPS = 3
    BOOST_DIRECTIONS = {
        **{(16, row): "right" for row in range(1, 6)},
        **{(col, 8): "down" for col in range(26, 31)},
        **{(24, row): "left" for row in range(18, 23)},
        **{(7, row): "left" for row in range(9, 14)},
    }
    BOOST_POSITIONS = tuple(BOOST_DIRECTIONS)

    ITEM_BOX_POSITIONS = ((21,1), (21,3), (21,5),(20,18),(20,20),(20,22)) #case = (colonne, ligne), ici une case sur 2 d'item, tuple car ne change jamais pendant la partie (immuable (merci python L3))

    @property
    def layout(self):
        return [
            "NNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN",
            "NRRRRRRRRRRRIIIIIIIIIIIIRRRRRRRN",
            "NRRRRRRRRRRRIIIIIIIIIIIIRRRRRRRN",
            "NRRRRRRRRRRRIIIIIIIIIIIIRRRRRRRN",
            "NRRRRRRRRRRRIIIIIIIIIIIIRRRRRRRN",
            "NRRRRRRRRRRRIIIIIIIIIIIIRRRRRRRN",
            "NRRRRRNNNNNNNNNNNNNNNNNNNNRRRRRN",
            "NRRRRRNNNNNNNNNNNNNNNNNNNNIIIIIN",
            "NRRRRRNNNNNNNNNNNNNNNNNNNNIIIIIN",
            "NRRRRRRRRRRRRRRNNNNNNNNNNNIIIIIN",
            "NRRRRRRRRRRRRRRNNNNNNNNNNNIIIIIN",
            "NRRRRRRRRRRRRRRNNNNNNNNNNNIIIIIN",
            "NRRRRRRRRRRRRRRNNNNNNNNNNNIIIIIN",
            "NRRRRRRRRRRRRRRNNNNNNNNNNNIIIIIN",
            "NNNNNNNNNNRRRRRNNNNNNNNNNNIIIIIN",
            "NNNNNNNNNNRRRRRNNNNNNNNNNNIIIIIN",
            "NNNNNNNNNNRRRRRNNNNNNNNNNNRRRRRN",
            "NNNNNNNNNNRRRRRNNNNNNNNNNNRRRRRN",
            "NNNNNNNNNNRRRRRRRRRRRRRRRRRRRRRN",
            "NNNNNNNNNNRRRRRRRRRRRRRRRRRRRRRN",
            "NNNNNNNNNNRRRRRRRRRRRRRRRRRRRRRN",
            "NNNNNNNNNNRRRRRRRRRRRRRRRRRRRRRN",
            "NNNNNNNNNNRRRRRRRRRRRRRRRRRRRRRN",
            "NNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN",
        ]

    def get_tile(self, character, col, row):

        if character == "R":
            if 18 <= row <= 22 and 16 <= col <= 25:
                return GrassTile(col, row)

            return RoadTile(col, row)
        
        if character == "N":
            if 17 <= row <= 22 and 1 <= col <= 6:
                return VoidTile(col, row)

            if 9 <= row <= 14 and 18 <= col <= 22:
                return VoidTile(col, row)

            return SnowTile(col, row)
        
        if character == "I":
            return IceTile(col, row)