import pygame
from model.objets.objet import Objet
from model.effets.boost import Boost

class Champignon(Objet):
    NOM = "Champignon"
    COULEUR = (230,60,60)
    def utiliser(self, model, joueur: int) -> None:
        model.ajouter_effet(joueur, Boost())

    def faire_icone(self, taille: int):
        """Dessine un champignon : chapeau rouge à pois blancs et pied beige"""
        icone = pygame.Surface((taille, taille), pygame.SRCALPHA) #image carrée transparente
        pied = pygame.Rect(taille * 0.36, taille * 0.45, taille * 0.28, taille * 0.47) #rectangle du pied, au milieu en bas
        pygame.draw.rect(icone, (245, 225, 190), pied, border_radius=taille // 10) #pied beige aux coins arrondis
        chapeau = pygame.Rect(taille * 0.06, taille * 0.08, taille * 0.88, taille * 0.56) #zone du chapeau, en haut
        pygame.draw.ellipse(icone, self.COULEUR, chapeau) #chapeau = ovale de la couleur du champignon, dessiné après le pied pour passer par-dessus
        for x, y, rayon in ((0.30, 0.32, 0.08), (0.62, 0.24, 0.09), (0.70, 0.46, 0.06), (0.45, 0.50, 0.05)): #position et taille de chaque pois
            pygame.draw.circle(icone, (250, 250, 250), (taille * x, taille * y), taille * rayon) #pois blanc
        return icone
    #faire_icone fait avec IA : prompt -> je travaille sur un projet en python et je fais actuellement le HUD voici une photo et le code de mon HUD
    #ici le code de ma classe champignon est ce que tu peux me dessiner un champignon de la taille de la petite icone a coté du rectangle HUD et m'expliquer ce que tu fais