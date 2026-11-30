import pygame
import math
from abc import ABC
from constants import (
    AIR_FRICTION, CAR_WIDTH, CAR_HEIGHT, TILE_SIZE
)


class Car(ABC):
    """Décrit le comportement d'une voiture. Pour pouvoir gérer le dérapage, on sépare la vitesse sur x et y.
    """

    ACCELERATION = 0.2
    BRAKING = 0.1
    ROTATION = 3
    MAX_REVERSE_SPEED = 3   # vitesse max en marche arrière

    # Réglages du drift
    DRIFT_SLIDE = 0.85      # part de la rotation que la vitesse ne suit pas
    DRIFT_RECOVERY = 0.025  # retour vers l'axe de la voiture (faible = drift long)
    MAX_DRIFT_ANGLE = 70    # angle max de dérapage sur terrain normal

    def __init__(self, start_col, start_row):

        self.x = start_col * TILE_SIZE + TILE_SIZE // 2
        self.y = start_row * TILE_SIZE + TILE_SIZE // 2
        self.vx = 0.0
        self.vy = 0.0
        self.angle = 0.0
        self.drift_angle = 0.0
        self.current_grip = 1
        self.current_drift_speed = 10
        self.current_steering = 1
        self.current_speed_multiplier = 1
        self.sprite = self.build_sprite()

    def accelerate(self) -> None:
        """Augmente la vitesse x et y de la voiture en fonction de l'accélération.
        """
        radians = math.radians(self.angle)

        self.vx += math.sin(radians) * self.ACCELERATION
        self.vy -= math.cos(radians) * self.ACCELERATION

    def brake(self) -> None:
        if self.forward_speed() <= -self.MAX_REVERSE_SPEED:
            return

        radians = math.radians(self.angle)
        braking = self.BRAKING * max(0.3, self.current_grip)

        self.vx -= math.sin(radians) * braking
        self.vy += math.cos(radians) * braking

    def forward_speed(self) -> float:
        """Vitesse le long de la voiture (négative en marche arrière).
        """
        radians = math.radians(self.angle)
        return self.vx * math.sin(radians) - self.vy * math.cos(radians)

    @property
    def is_drifting(self) -> bool:
        return abs(self.drift_angle) > 8

    def turn_right(self) -> None:
        """Calcul la vitesse réelle de la voiture pour pouvoir tourner lorsque la voiture est en marche.
        """
        speed = math.hypot(self.vx, self.vy)

        if speed < 0.5:
            return

        rotation = (self.ROTATION * self.current_steering * (speed / (speed + 1)) / (1 + speed * 0.05))

        # marche arrière : braquage inversé, pas de drift
        if self.forward_speed() < 0:
            self.angle -= rotation
            return

        self.angle += rotation

        # en drift, la vitesse ne suit qu'en partie la rotation : l'arrière part
        if speed > self.current_drift_speed:
            self.drift_angle -= rotation * self.DRIFT_SLIDE

    def turn_left(self) -> None:
        speed = math.hypot(self.vx, self.vy)

        if speed < 0.5:
            return

        rotation = (self.ROTATION * self.current_steering * (speed / (speed + 1)) / (1 + speed * 0.05))

        if self.forward_speed() < 0:
            self.angle += rotation
            return

        self.angle -= rotation

        if speed > self.current_drift_speed:
            self.drift_angle += rotation * self.DRIFT_SLIDE

    def update_surface(self, tile):

        self.current_grip = tile.TRACTION
        self.current_drift_speed = tile.DRIFT_SPEED
        self.current_speed_multiplier = tile.SPEED_MULTIPLIER
        self.current_steering = tile.STEERING

    def apply_grip(self):
        speed = math.hypot(self.vx, self.vy)
        forward = self.forward_speed()

        # marche arrière : on recule droit devant/derrière la voiture, sans drift
        if forward < 0:
            radians = math.radians(self.angle)
            self.drift_angle = 0.0
            self.vx = math.sin(radians) * forward
            self.vy = -math.cos(radians) * forward
            return

        grip = min(self.current_grip, 1)

        if speed > self.current_drift_speed:
            # drift : retour lent vers l'axe de la voiture (plus lent si peu de traction)
            self.drift_angle *= 1 - self.DRIFT_RECOVERY * max(0.4, grip)
        else:
            # sous drift_speed : l'adhérence revient vite
            self.drift_angle *= 1 - grip * 0.3

        # moins de traction = angle de dérapage plus grand
        limit = min(80, self.MAX_DRIFT_ANGLE * (2 - grip))
        self.drift_angle = max(-limit, min(limit, self.drift_angle))

        # la voiture va dans la direction angle + drift_angle
        radians = math.radians(self.angle + self.drift_angle)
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