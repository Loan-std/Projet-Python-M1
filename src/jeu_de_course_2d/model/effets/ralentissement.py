from model.effets.effet import Effet #class mère

class Ralentissement(Effet):
    """Ralentit la voiture pendant toute la duee de l'eeffet"""

    NOM = "Ralenti"

    def __init__(self, duree: int = 120, facteur: float = 0.97): 
        super().__init__(duree) #https://www.docstring.fr/glossaire/super/ donc exécute le init avec duree
        self.facteur = facteur #plus il est petit plus la voiture ralentit

    def maj(self, car) -> None:
        """Réduit le multiplicateur de vitesse de la voiture à chaque image"""
        car.current_speed_multiplier *= self.facteur 
        #pas besoin de remettre current_speed à 1 qd l'effet se termine car update_surface réécrit ce multiplicateur à partir de la case sous la voiture