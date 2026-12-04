from model.effets.effet import Effet #classe mère

class Invincible(Effet):
    """Effet de l'étoile : la voiture ignore le terrain et accélère plus"""
    NOM = "Etoile"

    def __init__(self, duree: int = 180): #180 images = 3 secondes
        super().__init__(duree)

    def maj(self, car) -> None:
        """À chaque image, remplace les valeurs du terrain par celles d'une route parfaite et donne une accélération en plus"""
        car.current_grip = 1 #adhérence parfaite : plus de dérapage sur glace ou herbe
        car.current_speed_multiplier = 1 #le terrain ne limite plus la vitesse
        car.current_acceleration_multiplier = 1 #ni l'accélération
        car.accelerate() #accélération supplémentaire, comme le Boost, mais avec les valeurs parfaites ci-dessus