import pygame #pour dessiner
from abc import ABC, abstractmethod

class Objet(ABC):
    """Objet ramasser par un joueur puis utiliser
    Chaque objet créer hérite de cette classe"""
    NOM = "Objet" #nom affiché dans le HUD
    COULEUR = (255,255,255) #couleur de l'objet dans le HUD

    @abstractmethod
    def utiliser(self, model, joueur:int) -> None: #un obj ne dure pas dans le temps si il doit duree ça sera alors un effet donc on peut que l'utiliser
        """Déclenche l'objet pour le joueur (1 ou 2)"""
        pass
    def faire_icone(self, taille: int) -> pygame.Surface:
        """Icone par défaut un rond"""
        icone = pygame.Surface((taille,taille), pygame.SRCALPHA)#image carré transparante
        pygame.draw.circle(icone,self.COULEUR, (taille//2, taille//2), taille//2)#rond de la couleur de l'objet
        return icone