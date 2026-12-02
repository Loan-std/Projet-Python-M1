from abc import ABC, abstractmethod #classe abstraite 

class Effet(ABC):
    """Effet temporaire appliqué à une voiture 
    Une effet dure un certain temps donc un certain nbr d'images et agit en 3 temps
    - Debut : une fois quand l'effet commence
    - maj : à chaque image tant que l'effet dure
    - fin : une fois quand l'effet se termine
    """

    NOM = "Effet" #nom de l'effet

    def __init__(self, duree: int):
        self.duree = duree #durée totale en image
        self.restant = duree #le nbr d'images restantes

    def debut(self, car) -> None:
        """Appelée une fois au début de l'effet"""
        pass #un effet ne fait rien de particulier au début
    
    @abstractmethod #rend maj obligatoire pour les classes filles
    def maj(self, car) -> None:
        """Appelee à chaque image tant que l'effet dure"""
        pass #un effet ne fait rien de particulier pendant la maj

    def fin(self, car) -> None:
        """Appelée une fois à la fin de l'effet"""
        pass #un effet ne fait rien de particulier a la fin

    def tic(self) -> None:
        """Retire une image au temps restant"""
        self.restant -= 1

    def est_fini(self) -> bool:
        """Renvoie True qd l'effet est termienr"""
        return self.restant <= 0 #comparaison evite d'utiliser if