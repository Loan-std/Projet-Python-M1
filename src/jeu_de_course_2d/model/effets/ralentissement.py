from model.effets.effet import Effet #class mère

class Ralentissement(Effet):
    """Ralentit la voiture pendant toute la duee de l'eeffet"""

    NOM = "Ralenti"

    def __init__(self, duree: int = 120, facteur: float = 0.98): 
        super().__init__(duree) #https://www.docstring.fr/glossaire/super/ donc exécute le init avec duree
        self.facteur = facteur #plus il est petit plus la voiture ralentit

    def maj(self, car) -> None:
        """Réduit le multiplicateur de vitesse de la voiture à chaque image"""
        car.vx *= self.facteur #vitesse horizontale multipliée par 0.98
        car.vy *= self.facteur #pareil pour la vitesse verticale
        #on agit sur la vitesse et pas sur current_speed_multiplier car celui-ci est remis à la valeur du terrain à chaque image par update_surface, avant d'être utilisé
