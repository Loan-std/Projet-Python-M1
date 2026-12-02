import pygame
import sys
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, FPS,
    GameState
)
from model.game_model import GameModel
from view.game_view import GameView
from controller.input_handler import InputHandler


class GameController:
    """Controlle les inputs et le rendu."""

    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.model = GameModel()
        self.view = GameView(self.screen)
        self.input_handler = InputHandler()
        self.running = True

    def run(self) -> None:
        """Commence la boucle infini du jeu."""

        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(FPS)

    def handle_events(self) -> None:
        """Gère les évènements (Appuie sur la croix pour ferméla fenêtre, appuie sur une touche,...)"""

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit()

            # Lecture si une touche est pressée
            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event.key)

    def handle_keydown(self, key: int) -> None:
        """Gère la ou les touches pressé en fonction de l'état de la fenêtre.

        Args:
            key (int): Nom de la touche pressée
        """

        state = self.model.state

        if state == GameState.MENU: #dans quel état est le jeu, soit menu
            self.handle_menu_key(key)
        elif state == GameState.CIRCUIT_SELECT: #soit sélection circuit
            self.handle_circuit_select_key(key)
        elif state == GameState.RACING:  #soit en course
            self.handle_racing_key(key)

    def handle_menu_key(self, key: int) -> None:
        if key == pygame.K_RETURN:
            self.model.state = GameState.CIRCUIT_SELECT

        elif key == pygame.K_ESCAPE:
            self.quit()

    def handle_circuit_select_key(self, key: int):
        if key == pygame.K_UP:
            self.model.selected_circuit = max(
                0,
                self.model.selected_circuit - 1)

        elif key == pygame.K_DOWN:
            self.model.selected_circuit = min(
                len(self.model.available_circuits) - 1,
                self.model.selected_circuit + 1)

        elif key == pygame.K_RETURN:

            self.model.load_circuit(
                self.model.selected_circuit)
            self.model.state = GameState.RACING

        elif key == pygame.K_ESCAPE:
            self.model.state = GameState.MENU

    def handle_racing_key(self, key: int) -> None: #agit directement en jeu
        """Gere les touches pendant la course et sur l'écran de fin"""
        if key == pygame.K_ESCAPE: #si touche echap
            self.model.state = GameState.MENU #change état du jeu retour menu
        elif key == pygame.K_BACKSPACE : #sinon entrée et course terminer
            self.model.load_circuit(self.model.selected_circuit) #recharge le circuit et relance
        elif key == pygame.K_SPACE:
            self.model.utiliser_objet(2) #joueur 2 utilise espace
        elif key == pygame.K_RETURN:
            self.model.utiliser_objet(1) #joueur 1 utilise entrée

    def update(self) -> None:
        """Mets à jour l'écran si le jeu est en pleine course."""

        if self.model.state != GameState.RACING:
            return
        
        if self.model.race_finished:
            return

        car_p1 = self.model.car_p1
        car_p2 = self.model.car_p2

        p1_input = self.input_handler.get_player1_inputs()
        p2_input = self.input_handler.get_player2_inputs()

        self.apply_input(car_p1, p1_input)
        self.apply_input(car_p2, p2_input)

        self.model.update()

    def apply_input(self, car, player_input) -> None:
        """Applique les actions du joueur.

        Args:
            car (Class): Classe de comportement d'une voiture
            player_input (dict): Dictionnaire des inputs que doit effectuer le joueur
        """
        tile = self.model.circuit.get_tile_at_pixel(car.x, car.y)
        if tile is not None:
            car.update_surface(tile)
        if player_input['accelerate']:
            car.accelerate()
        if player_input['braking']:
            car.brake()
        
        if player_input['turn_left']:
            car.turn_left()
        elif player_input['turn_right']:
            car.turn_right()

    def render(self) -> None:
        """Dessine le rendu graphique à l'écran."""
        self.view.draw(self.model)

    def quit(self) -> None:
        self.running = False
        pygame.quit()
        sys.exit()
