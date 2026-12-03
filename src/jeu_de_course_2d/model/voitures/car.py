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
    MAX_REVERSE_SPEED = 3   # vitesse max en marche arrière

    # Réglages de la physique
    ENGINE_POWER = 1         # puissance du moteur (poussée max = puissance / vitesse)
    DRAG_COEFF = 0.002       # traînée aérodynamique (proportionnelle à v²)
    ROLLING_RESISTANCE = 0.01  # résistance au roulement (proportionnelle à v)
    WHEELBASE = 40           # empattement de la voiture (px)
    MAX_STEER_ANGLE = 16     # braquage max des roues à l'arrêt (degrés)
    STEER_FALLOFF = 0.08     # le braquage diminue quand la vitesse augmente
    GRIP_ACCEL = 0.35        # accélération latérale max que les pneus peuvent encaisser (grip = 1)
    LATERAL_STIFFNESS = 0.5  # part de la vitesse latérale annulée par les pneus à chaque frame
    SLIDE_RATIO = 0.85       # le grip chute à 85 % une fois que la voiture glisse

    def __init__(self, start_col, start_row):

        self.x = start_col * TILE_SIZE + TILE_SIZE // 2
        self.y = start_row * TILE_SIZE + TILE_SIZE // 2
        self.vx = 0.0                               # vitesse sur x
        self.vy = 0.0                               # vitesse sur y
        self.angle = 0.0                            # angle de la voiture en degrés
        self.drift_angle = 0.0                      # angle utilisé pour l'effet de drift
        self.current_grip = 1                       # grip du terrain
        self.current_steering = 1                   # efficacité du dérapage
        self.current_speed_multiplier = 1           # multiplicateur de vitesse pour un terrain
        self.current_acceleration_multiplier = 1    # multiplicateur d'accélération pour un terrain
        self.sprite = self.build_sprite()           # crée l'image de la voiture

    def accelerate(self) -> None:
        """Fait accélérer la voiture dans la direction vers laquelle elle est orientée.
        """
        # Conversion de l'angle en radians pour utiliser les fonctions trigonométriques.
        radians = math.radians(self.angle)

        # Applique une accélération selon l'orientation de la voiture.
        forward = self.forward_speed()
        max_force = self.ACCELERATION * self.current_acceleration_multiplier

        # Limite la puissance du moteur (F = P / v), et ne dépasse jamais plus que ce que l'adhérence permet.
        power = self.ENGINE_POWER * self.current_speed_multiplier
        engine_force = min(max_force , power / max(abs(forward), 1), self.GRIP_ACCEL * max(0.05, self.current_grip))

        self.vx += math.sin(radians) * engine_force
        self.vy -= math.cos(radians) * engine_force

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

    def steering_rotation(self, speed) -> float:
        """Calcule la rotation (en degrés) de la voiture sur une frame avec le modèle bicyclette : v * tan(braquage) / empattement.
        """
        steer = math.radians(self.MAX_STEER_ANGLE / (1 + self.STEER_FALLOFF * speed)) * self.current_steering
        return math.degrees(abs(self.forward_speed()) * math.tan(steer) / self.WHEELBASE)

    def turn_right(self) -> None:
        """Fait tourner la voiture vers la droite.
        """
        # Calcule de la vitesse de la voiture.
        speed = math.hypot(self.vx, self.vy)

        # En dessous de cette vitesse, la voiture ne tourne pas.
        if speed < 0.5:
            return

        # Calcul de l'intensité du braquage en fonction de la vitesse et du steering pour un comportement 'réaliste'.
        rotation = self.steering_rotation(speed)

        # Si la voiture recule, le braquage est inversé.
        if self.forward_speed() < 0:
            self.angle -= rotation
            return

        # Rotation normale vers la droite.
        self.angle += rotation

    def turn_left(self) -> None:
        """Fait tourner la voiture vers la gauche.
        """
        speed = math.hypot(self.vx, self.vy)
        if speed < 0.5:
            return

        rotation = self.steering_rotation(speed)

        if self.forward_speed() < 0:
            self.angle += rotation
            return

        self.angle -= rotation

    def update_surface(self, tile) -> None:
        """Récupère les propriétés de la surface en dessous de la voiture.

        Args:
            tile (Tile): Surface situé sous la voiture
        """
        self.current_grip = tile.TRACTION
        self.current_speed_multiplier = tile.SPEED_MULTIPLIER
        self.current_steering = tile.STEERING
        self.current_acceleration_multiplier = tile.ACCELERATION_MULTIPLIER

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

        # Calcule de la vitesse latéral la voiture.
        radians = math.radians(self.angle)
        lateral = self.vx * math.cos(radians) + self.vy * math.sin(radians)

        # Correction de l'angle de dérapage de la voiture.
        correction = self.LATERAL_STIFFNESS * lateral

        # Calcul de la force maximale que les pneus peuvent exercer en fonction de l'adhérence du terrain.
        max_correction = self.GRIP_ACCEL * max(0.05, grip)

        # Si la force demandée dépasse l'adhérence, les pneus décrochent et la voiture dérape. Une nouvelle correction d'angle est calculé
        # pour que la voiture se replace moins facilement.
        if abs(correction) > max_correction:
            correction = math.copysign(max_correction * self.SLIDE_RATIO, lateral)

        # Pour ne peut pas retirer plus de vitesse latérale qu'il n'y en a et que la voiture n'oscille pas à cause de son signe.
        correction = math.copysign(min(abs(correction), abs(lateral)), lateral)

        self.vx -= math.cos(radians) * correction
        self.vy -= math.sin(radians) * correction

        # Calcule l'angle de dérapage correspondant à l'écart entre la direction de la voiture et celle de son mouvement réel.
        if speed > 0.5:
            self.drift_angle = math.degrees(math.atan2(lateral - correction, forward))
        else:
            self.drift_angle = 0.0

    def update_position(self) -> None:
        """Mets à jour la position de la voiture en prenant en compte le frottement de l'air, du ralentissement du terrain
        et des autres paramètres calculés dans apply_grip.
        """
        self.apply_grip()

        speed = math.hypot(self.vx, self.vy)
        # Calcule de la force de résistance de la voiture.
        drag = self.DRAG_COEFF * speed**2 + self.ROLLING_RESISTANCE * max(0.3, min(self.current_grip, 1)) * speed
    
        if speed > 0:
            drag = min(drag, speed)
            self.vx -= (self.vx / speed) * drag
            self.vy -= (self.vy / speed) * drag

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