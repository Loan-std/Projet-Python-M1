import pygame
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, TILE_SIZE,
    COLOR_BG, COLOR_TEXT, COLOR_ACCENT, COLOR_PANEL, COLOR_PANEL_BORDER,
    GameState
)
from model.game_model import GameModel


class GameView:

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.font = pygame.font.SysFont("Arial", 24)
        self.police_grand = pygame.font.SysFont("Arial", 48, bold = True) #https://www.pygame.org/docs/ref/font.html#pygame.font.init, bold = gras, créer la police une seul fois au démarage
        self.police_hud = pygame.font.SysFont("Arial", 20, bold = True) #nouvelle police plus petite pour le hud en jeu
        self.police_effet = pygame.font.SysFont("Arial", 15) #police encore plus petite pour le nom des effets

    def draw(self, model: GameModel) -> None:
        """Dessine sur l'écran en fonction de l'état du jeu.

        Args:
            model (GameModel): classe du dossier 'model'
        """
        self.screen.fill(COLOR_BG)
        if model.state == GameState.MENU:
            self._draw_menu(model)
        elif model.state == GameState.RACING:
            self._draw_racing(model)
        elif model.state == GameState.CIRCUIT_SELECT:
            self._draw_circuit_select(model)
        pygame.display.flip()   # Mets à jour les modifications graphiques

    def _draw_menu(self, model: GameModel) -> None:
        cx = WINDOW_WIDTH // 2

        title_surf = self.font.render(
            "Jeu de course 2D", True, COLOR_ACCENT)
        self.screen.blit(title_surf, title_surf.get_rect(center=(cx, 160)))

        options = [("JOUER (Enter)", GameState.RACING),
                   ("QUITTER (Escape)", None)]
        for i, (label, _) in enumerate(options):
            y = 320 + i * 80
            rect = pygame.Rect(cx - 140, y - 25, 280, 50)
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER,
                             rect, 2, border_radius=8)
            text_surf = self.font.render(
                label, True, COLOR_ACCENT if i == 0 else COLOR_TEXT)
            self.screen.blit(text_surf, text_surf.get_rect(center=rect.center))

    def _draw_ecran_fin(self, model: GameModel) -> None:
        """Affiche l'écran de fin par dessus la course"""
        #Ajout d'un voile noir un peu transparent sur tout l'écran
        voile = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA) #https://www.pygame.org/docs/ref/surface.html, surface = une image sur laquelle on peut dessiner
        voile.fill((0,0,0,160)) #rouge, vert, bleu = 0 donc noir dernier numéro = opacité
        self.screen.blit(voile,(0,0)) #ajout d'un voile sur la fenetre, 0,0 = en haut à gauche (origine)
        #Ajout d'un panneau d'affichage au centre
        largeur = 480 #largeur de la panneau
        hauteur = 240 #hauteur de la panneau
        x = (WINDOW_WIDTH - largeur) // 2 #bord gauche
        y = (WINDOW_HEIGHT - hauteur) //2 #bord haut
        panneau = pygame.Rect(x,y,largeur,hauteur) #https://www.pygame.org/docs/ref/rect.html, x= bord gauche, y =bord haut, largeur et hauteur, rect = une zone
        pygame.draw.rect(self.screen, COLOR_PANEL, panneau, border_radius = 12) #https://www.pygame.org/docs/ref/draw.html#pygame.draw.rect, dessine un rectangle dans la fenetre, couleur, dans la zone panneau, bord arrondi
        pygame.draw.rect(self.screen, COLOR_PANEL_BORDER, panneau,2, border_radius=12) #pour créer une bordure
        centre_x = WINDOW_WIDTH //2 #centre

        #Ajout résultat 
        if len(model.winners) == 1:
            resultat = f"Joueur {model.winners[0]} gagne !"
        else:
            resultat = "Égalité !"
        titre = self.police_grand.render(resultat, True,COLOR_ACCENT) #.render = renvoie une surface avec le texte dessiner, True lisse les bords
        rect_titre = titre.get_rect() #creer un rectangle de la même taille que l'image
        rect_titre.center = (centre_x, y + 60) #on déplace le rectangle créer
        self.screen.blit(titre, rect_titre) #on colle l'image du texte à l'endroit à l'endroit du rectangle qu'on vient de déplacer
        #Tours de chaque joueur
        texte_j1 = f"J1 : {model.completed_laps[1]}/{model.required_laps} tours"
        texte_j2 = f"J2 : {model.completed_laps[2]}/{model.required_laps} tours"
        tours = self.font.render(texte_j1 + "       " + texte_j2, True, COLOR_TEXT) #render pour encore transformer en image
        rect_tours = tours.get_rect() #creer un rectangle de la même taille que l'image
        rect_tours.center = (centre_x, y + 130) #on déplace le rectangle créer
        self.screen.blit(tours, rect_tours) #on colle l'image
        #consignes
        consignes = self.font.render("Retour arrière : rejouer      Échap : menu",True, COLOR_TEXT) #pareil qu'avant
        rect_consignes = consignes.get_rect()
        rect_consignes.center = (centre_x, y +195) 
        self.screen.blit(consignes, rect_consignes) #pareil qu'avant
        
    def _draw_hud_joueur(self, model: GameModel, joueur: int) -> None:
        """Affiche une barre en haut de l'écran par joueur pour les tours checkpoint et objets"""
        if joueur == 1: #joueur 1 à gauche
            panneau = pygame.Rect(4,2,250,28)#zone du texte (bord gauche, bord haut, largeur, hauteur)
            case_objet = pygame.Rect(258,2,28,28)
            checkpoint = model.visited_checkpoints_p1 #checkpoint dékà passé par j1
        else: #j2 à droite en miroir
            panneau = pygame.Rect(WINDOW_WIDTH - 254,2,250,28)#collé de l'autre coté même taille
            case_objet = pygame.Rect(WINDOW_WIDTH - 286, 2,28,28)#case de l'objet j2
            checkpoint = model.visited_checkpoints_p2 #checkpoint déja passer j2
        for zone in (panneau, case_objet): #meme style pour les deux zones
            pygame.draw.rect(self.screen, COLOR_PANEL, zone, border_radius=6)#fond
            pygame.draw.rect(self.screen,COLOR_PANEL_BORDER,zone,border_radius=6)#bordure
        objet = model.objet_detenu[joueur]#obj tenu par ce joueur
        if objet is not None: #seulement si il a un obj
            icone = objet.faire_icone(24)#l'objet fabrique sa propre image de 24 pixels
            self.screen.blit(icone,icone.get_rect(center=case_objet.center))
        texte = self.police_hud.render(
            f"J{joueur} : {model.completed_laps[joueur]}/{model.required_laps} tours" 
            f"| C : {len(checkpoint)}/{len(model.checkpoint_lines)}", True, COLOR_TEXT)
        self.screen.blit(texte, texte.get_rect(center=panneau.center)) #texte centrer dans le panneau
    
        for numero, effet in enumerate(model.effets_actifs[joueur]): #parcourt les effets actifs du joueur
            if joueur == 1:
                x = 290 + numero * 112 #J1 : les effets s'ajoutent vers la droite, après la case de l'objet
            else:
                x = WINDOW_WIDTH - 398 - numero * 112 #J2 : les effets s'ajoutent vers la gauche
            zone_effet = pygame.Rect(x, 2, 108, 28) #petite zone de 108 x 28 pour un effet
            pygame.draw.rect(self.screen, COLOR_PANEL, zone_effet, border_radius=6) #fond
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER, zone_effet, 2, border_radius=6) #bordure
            nom = self.police_effet.render(effet.NOM, True, COLOR_TEXT) #image du nom de l'effet
            self.screen.blit(nom, nom.get_rect(center=(zone_effet.centerx, zone_effet.y + 11))) #nom centré en haut de la zone
            largeur_max = zone_effet.width - 12 #largeur de la barre quand l'effet commence (6 pixels de marge de chaque côté)
            largeur_barre = int(largeur_max * effet.restant / effet.duree) #la barre rétrécit avec le temps restant
            pygame.draw.rect(self.screen, COLOR_ACCENT, (zone_effet.x + 6, zone_effet.y + 21, largeur_barre, 4)) #barre jaune de 4 pixels en bas de la zone

    def _draw_racing(self, model: GameModel) -> None:
        """Dessine le circuit du jeu.

        Args:
            model (GameModel): class du dossier 'model'
        """

        if model.circuit is None:
            return
        # Dessine le circuit
        for row_idx, row in enumerate(model.circuit.grid):
            for col_idx, tile in enumerate(row):
                sprite = tile.get_sprite(TILE_SIZE)
                self.screen.blit(
                    sprite, (col_idx * TILE_SIZE, row_idx * TILE_SIZE))

        # Angles de rotation de l'image initialement orientée vers la droite.
        rotations = {
            "right": 0,
            "down": -90,
            "left": 180,
            "up": 90,
        }

        # Dessine les chevrons dans le sens de circulation du circuit.
        for col, row in model.boost_positions:
            arrow_surface = pygame.Surface(
                (TILE_SIZE, TILE_SIZE),
                pygame.SRCALPHA,
            )

            for offset in (0.25, 0.55):
                points = [
                    (TILE_SIZE * offset, TILE_SIZE * 0.25),
                    (TILE_SIZE * (offset + 0.2), TILE_SIZE * 0.5),
                    (TILE_SIZE * offset, TILE_SIZE * 0.75),
                ]
                pygame.draw.lines(
                    arrow_surface,
                    COLOR_ACCENT,
                    False,
                    points,
                    3,
                )

            direction = model.boost_directions[(col, row)]
            rotated_arrow = pygame.transform.rotate(
                arrow_surface,
                rotations[direction],
            )
            arrow_rect = rotated_arrow.get_rect(
                center=(
                    col * TILE_SIZE + TILE_SIZE // 2,
                    row * TILE_SIZE + TILE_SIZE // 2,
                )
            )
            self.screen.blit(rotated_arrow, arrow_rect)

       # Dessine le damier sur toute la ligne de départ et d'arrivée.
        for col, row in model.finish_line:
            for square_row in range(2):
                for square_col in range(2):
                    color = (245, 245, 245)
                    if (square_row + square_col) % 2 == 0:
                        color = (20, 20, 20)

                    left = col * TILE_SIZE + square_col * TILE_SIZE // 2
                    top = row * TILE_SIZE + square_row * TILE_SIZE // 2
                    right = col * TILE_SIZE + (square_col + 1) * TILE_SIZE // 2
                    bottom = row * TILE_SIZE + (square_row + 1) * TILE_SIZE // 2

                    pygame.draw.rect(
                        self.screen,
                        color,
                        (left, top, right - left, bottom - top),
                    )

        # Affiche les points de passage par-dessus les terrains.
        for checkpoint_id, line in enumerate(model.checkpoint_lines):
            color = (0, 220, 255)
            if (
                checkpoint_id in model.visited_checkpoints_p1
                or checkpoint_id in model.visited_checkpoints_p2
            ):
                color = (80, 255, 80)

            for col, row in line:
                # Relie les bandes pour couvrir toute la largeur de la piste.
                checkpoint_rect = pygame.Rect(
                    col * TILE_SIZE,
                    row * TILE_SIZE + TILE_SIZE // 2 - 3,
                    TILE_SIZE,
                    6,
                )
                pygame.draw.rect(self.screen, color, checkpoint_rect)

        #Dessine bloc obj
        for col, row in model.item_box_positions: #parcourt toute les positions des bloc d'obj
            bloc = pygame.Rect(col * TILE_SIZE, row * TILE_SIZE, TILE_SIZE, TILE_SIZE) #pour faire un carrée de la taille de la case
            pygame.draw.rect(self.screen, (255,215,0),bloc)#carré jaune
            pygame.draw.rect(self.screen,(137,81,41), bloc,2)#pour créer une bordure marron de 2 pixel
            texte = self.font.render("?", True,(245,245,245))#image du texte "?" 
            self.screen.blit(texte, texte.get_rect(center=bloc.center)) #colle ? au centre du bloc

        # Dessine les bananes posées sur la piste
        for banane in model.bananes: #chaque banane posée
            icone = banane.faire_icone(24) #même dessin que dans le HUD
            self.screen.blit(icone, icone.get_rect(center=(banane.x, banane.y))) #centrée sur sa position

        for car in (model.car_p1, model.car_p2):

            if car is None:
                continue

            surf, rect = car.get_rotated_sprite()
            self.screen.blit(surf, rect)
        #Affiche la barre HUD de chaque joueur 
        self._draw_hud_joueur(model,1)
        self._draw_hud_joueur(model,2)

        if model.race_finished:
            result = "Egalite !"
            if len(model.winners) == 1:
                result = f"Joueur {model.winners[0]} gagne !"

            finish_text = self.font.render(
                result,
                True,
                COLOR_ACCENT,
            )
            finish_rect = finish_text.get_rect(
                center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)
            )
            self._draw_ecran_fin(model)#appel de la nouvelle méthode pour écran de fin de course


    def _draw_circuit_select(self, model: GameModel) -> None:

        title_font = pygame.font.SysFont("Arial", 48, bold=True)
        option_font = pygame.font.SysFont("Arial", 36)

        title = title_font.render(
            "CHOIX DU CIRCUIT",
            True,
            COLOR_ACCENT
        )

        title_rect = title.get_rect(
            center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 3)
        )

        self.screen.blit(title, title_rect)

        circuits = model.available_circuits

        start_y = WINDOW_HEIGHT // 2

        for i, name in enumerate(circuits):

            color = (
                COLOR_ACCENT
                if i == model.selected_circuit
                else COLOR_TEXT
            )

            prefix = "> " if i == model.selected_circuit else "  "

            text = option_font.render(
                prefix + name,
                True,
                color
            )

            text_rect = text.get_rect(
                center=(WINDOW_WIDTH // 2, start_y + i * 60)
            )

            self.screen.blit(text, text_rect)
