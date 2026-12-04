import pygame #pour dessiner l'icône
import math #pour sin et cos
from model.objets.objet import Objet

class Banane(Objet):
    NOM = "Banane"
    COULEUR = (240, 210, 40) #jaune banane

    def utiliser(self, model, joueur: int) -> None:
        """Pose la banane sur la piste, derrière la voiture du joueur"""
        if joueur == 1:
            car = model.car_p1
        else:
            car = model.car_p2
        radians = math.radians(car.angle) #angle de la voiture en radians pour sin et cos
        self.x = car.x - math.sin(radians) * 40 #40 pixels derrire la voiture
        self.y = car.y + math.cos(radians) * 40
        model.bananes.append(self) #la banane elle-meme est ajoutée a la liste des bananes pose sur la piste

    def faire_icone(self, taille: int) -> pygame.Surface:
        """Dessine une banane : un croissant jaune avec un contour"""
        icone = pygame.Surface((taille, taille), pygame.SRCALPHA) #image carree transparente
        pygame.draw.circle(icone, (120, 90, 10), (taille * 0.5, taille * 0.5), taille * 0.47) #disque marron qui servira de contour
        pygame.draw.circle(icone, self.COULEUR, (taille * 0.5, taille * 0.5), taille * 0.42) #disque jaune 
        pygame.draw.circle(icone, (0, 0, 0, 0), (taille * 0.66, taille * 0.34), taille * 0.36) #il reste un croissant
        return icone