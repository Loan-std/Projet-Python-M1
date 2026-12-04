import pygame #pour dessiner l'icône
import math #pour cos et sin (les pointes de l'étoile)
from model.objets.objet import Objet
from model.effets.invinsible import Invincible

class Etoile(Objet):
    NOM = "Etoile"
    COULEUR = (255, 215, 0) #doré

    def utiliser(self, model, joueur: int) -> None:
        """Rend le joueur invincible pendant 3 secondes"""
        model.ajouter_effet(joueur, Invincible())

    def faire_icone(self, taille: int) -> pygame.Surface:
        """Dessine une étoile à 5 branches"""
        icone = pygame.Surface((taille, taille), pygame.SRCALPHA) #image carrée transparente
        centre = taille / 2
        points = [] #les 10 sommets de l'étoile : 5 pointes et 5 creux, en alternance
        for i in range(10):
            angle = math.radians(-90 + i * 36) #on tourne de 36° à chaque sommet (360 / 10), en partant du haut (-90°)
            if i % 2 == 0: #sommet pair : une pointe, loin du centre
                rayon = taille * 0.48
            else: #sommet impair : un creux, près du centre
                rayon = taille * 0.2
            points.append((centre + math.cos(angle) * rayon, centre + math.sin(angle) * rayon)) #position du sommet
        pygame.draw.polygon(icone, self.COULEUR, points) #étoile pleine
        pygame.draw.polygon(icone, (180, 120, 0), points, 1) #contour plus foncé d'1 pixel
        return icone