import pygame
from abc import ABC
from constants import TILE_SIZE


class Tile(ABC):
    """
    Classe de base pour toutes les tuiles.

    Une tuile possède :
    - une position dans la grille
    - un sprite mis en cache
    - une couleur spécifique définie par les classes filles
    """

    # Réglage des propriétés de terrain
    TRACTION = 1.0                  # adhérence du terrain
    SPEED_MULTIPLIER = 1.0          # multiplicateur de vitesse associé au terrain
    ACCELERATION_MULTIPLIER = 1.0   # multiplicateur d'accélération associé au terrain
    STEERING = 1                    # capacité du braquage lié au terrain

    def __init__(self, col: int, row: int):
        self.col = col
        self.row = row
        self.sprite: pygame.Surface | None = None

    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:

        if self.sprite and self.sprite.get_width() == tile_size:
            return self.sprite

        surface = pygame.Surface((tile_size, tile_size))
        surface.fill(self.COLOR)

        surface = pygame.Surface((tile_size, tile_size))
        surface.fill(self.COLOR)
        line_color = tuple(min(255, value + 10) for value in self.COLOR)
        pygame.draw.line(
            surface, line_color, (0, 0), (tile_size - 1, 0), 1
        )
        pygame.draw.line(
            surface, line_color, (0, 0), (0, tile_size - 1), 1
        )
        self.sprite = surface
        return self.sprite