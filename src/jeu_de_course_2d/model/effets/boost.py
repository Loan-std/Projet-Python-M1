from model.effets.effet import Effet

class Boost(Effet):
    """Accèle fortement la voiture"""
    NOM = "Boost"
    def __init__(self, duree: int = 60, puissance: int = 1): 
            super().__init__(duree) #https://www.docstring.fr/glossaire/super/ donc exécute le init avec duree
            self.puissance = puissance #nbr d'accélération en plus par image
    
    def maj(self, car) -> None:
        """Donne des accélérations supp à chaque image"""
        for _ in range(self.puissance):
               car.accelerate() #methode dans car
        #