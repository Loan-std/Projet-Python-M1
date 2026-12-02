import pygame
import math
from abc import ABC, abstractmethod
from constants import (
    AIR_FRICTION, CAR_WIDTH, CAR_HEIGHT, TILE_SIZE
)


class Car(ABC):
    """Décrit le comportement d'une voiture.
    """

    ACCELERATION = 0.2
    BRAKING = 0.1
    ROTATION = 3            # rotation de la voiture
    MAX_REVERSE_SPEED = 3   # vitesse max en marche arrière

    # Réglages du drift
    DRIFT_SLIDE = 0.85      # part de la rotation que la vitesse ne suit pas
    DRIFT_RECOVERY = 0.025  # retour vers l'axe de la voiture (faible = drift long)
    MAX_DRIFT_ANGLE = 60    # angle max de dérapage sur terrain normal

    def __init__(self, start_col, start_row):

        self.x = start_col * TILE_SIZE + TILE_SIZE // 2
        self.y = start_row * TILE_SIZE + TILE_SIZE // 2
        self.vx = 0.0                           # vitesse sur x
        self.vy = 0.0                           # vitesse sur y
        self.angle = 0.0                        # angle de la voiture en degrés
        self.drift_angle = 0.0                  # angle utilisé pour l'effet de drift
        self.current_grip = 1                   # grip du terrain
        self.current_acceleration_factor = 1.0  # coefficient du terrain appliqué à l'accélération
        self.current_drift_speed = 10           # vitesse où la voiture peu démarrer
        self.current_drift_friction = 0.0       # coefficient de frottement pendant le dérapage
        self.current_steering = 1               # efficacité du dérapage
        self.current_speed_multiplier = 1       # multiplicateur de vitesse d'un terrain
        self.sprite = self.build_sprite()       # crée l'image de la voiture

    def accelerate(self) -> None:
        """Fait accélérer la voiture dans la direction vers laquelle elle est orientée.
        """
        # Conversion de l'angle en radians pour utiliser les fonctions trigonométriques.
        radians = math.radians(self.angle)

        # Une faible traction réduit l'accélération disponible.
        acceleration = self.ACCELERATION * self.current_acceleration_factor

        # Applique une accélération selon l'orientation de la voiture.
        self.vx += math.sin(radians) * acceleration
        self.vy -= math.cos(radians) * acceleration

    def brake(self) -> None:
        """Fait reculer la voiture jusqu'à une vitesse maximale en marche arrière. Le freinage est influencé par l'adhérence du terrain.
        """
        # Empêche de dépasser la vitesse maximale autorisée en marche arrière.
        if self.forward_speed() <= -self.MAX_REVERSE_SPEED:
            return

        radians = math.radians(self.angle)

        # Intensité du freinage. Même sur une surface très glissante, le freinage conserve une efficacité minimale.
        braking = self.BRAKING * max(0.3, self.current_grip)

        # Applique une accélération inverse à celle utilisée pour avancer.
        self.vx -= math.sin(radians) * braking
        self.vy += math.cos(radians) * braking

    def forward_speed(self) -> float:
        """Calcule de la vitesse de la voiture dans la direction où elle avance.

        Returns:
            float: vitesse de la voiture sur l'axe longitutinal de celle-ci (de l'avant/arrière)
        """
        radians = math.radians(self.angle)
        return self.vx * math.sin(radians) - self.vy * math.cos(radians)

    @property
    def is_drifting(self) -> bool:
        return abs(self.drift_angle) > 8

    def turn_right(self) -> None:
        """Fait tourner la voiture vers la droite.
        """
        # Calcule de la vitesse de la voiture.
        speed = math.hypot(self.vx, self.vy)

        # En dessous de cette vitesse, la voiture ne tourne pas.
        if speed < 0.5:
            return

        # Calcul de l'intensité du braquage en fonction de la vitesse et du steering pour un comportement 'réaliste'.
        rotation = (self.ROTATION * self.current_steering * (speed / (speed + 1)) / (1 + speed * 0.05))

        # Si la voiture recule, le braquage est inversé.
        if self.forward_speed() < 0:
            self.angle -= rotation
            return

        # Rotation normale vers la droite.
        self.angle += rotation

        # À haute vitesse, la voiture entre progressivement en dérapage et le mouvement réel ne suit plus complètement l'orientation du véhicule.
        if speed > self.current_drift_speed:
            self.drift_angle -= rotation * self.DRIFT_SLIDE

    def turn_left(self) -> None:
        """Fait tourner la voiture vers la gauche.
        """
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

    def update_surface(self, tile) -> None:
        """Récupère les propriétés de la surface en dessous de la voiture.

        Args:
            tile (Tile): Surface situé sous la voiture
        """
        self.current_grip = tile.TRACTION
        self.current_acceleration_factor = tile.ACCELERATION_FACTOR
        self.current_drift_speed = tile.DRIFT_SPEED
        self.current_drift_friction = tile.DRIFT_FRICTION
        self.current_speed_multiplier = tile.SPEED_MULTIPLIER
        self.current_steering = tile.STEERING

    def apply_grip(self) -> None:
        speed = math.hypot(self.vx, self.vy)
        forward = self.forward_speed()

        # Si in est en marche arrière, on recule droit sans drift.
        if forward < 0:
            radians = math.radians(self.angle)
            self.drift_angle = 0.0
            self.vx = math.sin(radians) * forward
            self.vy = -math.cos(radians) * forward
            return

        grip = min(self.current_grip, 1)
        # Si notre vitesse est suffisament grande, le retour à la normale de l'axe de la voiture en dérapage se fait aussi brutalement que le grip est petit.
        # Sinon le retour à la normale de l'axe de la voiture se fait de manière progressif.
        if speed > self.current_drift_speed:
            self.drift_angle *= 1 - self.DRIFT_RECOVERY * max(0.4, grip)
        else:
            self.drift_angle *= 1 - grip * 0.3

        # Limite l'angle maximal du dérapage. L'angle max dépend du grip.
        limit = min(80, self.MAX_DRIFT_ANGLE * (2 - grip))
        self.drift_angle = max(-limit, min(limit, self.drift_angle))

        # La voiture va dans sa direction + la direction du drift.
        radians = math.radians(self.angle + self.drift_angle)
        self.vx = math.sin(radians) * speed
        self.vy = -math.cos(radians) * speed

    def update_position(self) -> None:
        """Mets à jour la position de la voiture en prenant en compte le frottement de l'air, du ralentissement du terrain
        et des autres paramètres calculés dans apply_grip.
        """
        self.apply_grip()

        if self.is_drifting:
            friction_factor = 1.0 - self.current_drift_friction
            self.vx *= friction_factor
            self.vy *= friction_factor

        self.vx *= AIR_FRICTION * self.current_speed_multiplier
        self.vy *= AIR_FRICTION * self.current_speed_multiplier

        self.x += self.vx
        self.y += self.vy

    @abstractmethod
    def build_sprite(self):
        pass

    def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]:
        """Fait tourner le sprite de la voiture en fonction de l'angle.

        Returns:
            tuple[pygame.Surface, pygame.Rect]: Retourne le sprite pivoté et le rectangle associé dans un tuple.
        """
        rotated = pygame.transform.rotate(self.sprite, -self.angle)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect