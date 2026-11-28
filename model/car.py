import pygame
import math
from constants import (
    AIR_FRICTION, CAR_WIDTH, CAR_HEIGHT, TILE_SIZE
)

from abc import ABC
import pygame
import math

class Car(ABC):
    """Décrit le comportement d'une voiture. Pour pouvoir gérer le dérapage, on sépare la vitesse sur x et y.
    """

    ACCELERATION = 0.2
    BRAKING = 0.1
    ROTATION = 3

    def __init__(self, start_col, start_row):

        self.x = start_col * TILE_SIZE + TILE_SIZE // 2
        self.y = start_row * TILE_SIZE + TILE_SIZE // 2
        self.vx = 0.0
        self.vy = 0.0
        self.angle = 0.0
        self.slip = 0.0
        self.current_grip = 1
        self.current_drift_speed = 10
        self.current_steering = 1
        self.current_speed_multiplier = 1
        self.drift_angle = 0.0
        self.drift_velocity = 0.0
        self.sprite = self.build_sprite()

    def accelerate(self) -> None:
        """Augmente la vitesse x et y de la voiture en fonction de l'accélération.
        """
        radians = math.radians(self.angle)

        self.vx += math.sin(radians) * self.ACCELERATION
        self.vy -= math.cos(radians) * self.ACCELERATION

    def brake(self) -> None:
        radians = math.radians(self.angle)
        braking = self.BRAKING * max(0.3, self.current_grip)

        self.vx -= math.sin(radians) * braking
        self.vy += math.cos(radians) * braking

    def turn_right(self) -> None :
        """Calcul la vitesse réelle de la voiture pour pouvoir tourner lorsque la voiture est en marche.
        """
        speed = math.hypot(self.vx, self.vy)

        if speed < 0.5:
            return

        rotation = (
            self.ROTATION
            * self.current_steering
            * (speed / (speed + 1))
            / (1 + speed * 0.05)
        )

        self.angle += rotation
            

    def turn_left(self) -> None:
        speed = math.hypot(self.vx, self.vy)

        if speed < 0.5:
            return

        rotation = (
            self.ROTATION
            * self.current_steering
            * (speed / (speed + 1))
            / (1 + speed * 0.05)
        )

        self.angle -= rotation

    def update_surface(self, tile):

        self.current_grip = tile.TRACTION
        self.current_drift_speed = tile.DRIFT_SPEED
        self.current_speed_multiplier = tile.SPEED_MULTIPLIER
        self.current_steering = tile.STEERING

    def apply_grip(self):

        speed = math.hypot(self.vx, self.vy)

        if speed < 0.01:
            return

        # direction réelle de déplacement
        velocity_angle = math.degrees(
            math.atan2(self.vx, -self.vy)
        )

        # différence entre la voiture et la vitesse
        slip_angle = (velocity_angle - self.angle + 180) % 360 - 180

        self.slip = slip_angle

        # plus on a d'adhérence, plus la vitesse se réaligne vite
        correction = self.current_grip * 0.06

        velocity_angle -= slip_angle * correction

        radians = math.radians(velocity_angle)

        self.vx = math.sin(radians) * speed
        self.vy = -math.cos(radians) * speed

    def update_position(self) -> None:
        """Mets à jour la position de la voiture en prenant en compte le frottement de l'air.
        """
        self.apply_grip()

        self.vx *= AIR_FRICTION * self.current_speed_multiplier
        self.vy *= AIR_FRICTION * self.current_speed_multiplier

        self.x += self.vx
        self.y += self.vy

    def build_sprite(self) -> pygame.Surface:
        surf = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(surf, (255, 0, 0), (0, 0, CAR_WIDTH,
                         CAR_HEIGHT), border_radius=5)
        return surf

    def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]:
        """Change l'orientation de la voiture.
        """

        rotated = pygame.transform.rotate(self.sprite, -self.angle)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect
