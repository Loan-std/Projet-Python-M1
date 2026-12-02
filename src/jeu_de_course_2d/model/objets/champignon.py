from model.objets.objet import Objet
from model.effets.boost import Boost

class Champignon(Objet):
    NOM = "Champignon"
    COULEUR = (230,60,60)
    def utiliser(self, model, joueur: int) -> None:
        model.ajouter_effet(joueur, Boost())