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
            if checkpoint_id in model.visited_checkpoints_p1:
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

        # Dessine la voiture
        for car in (model.car_p1, model.car_p2):

            if car is None:
                continue

            surf, rect = car.get_rotated_sprite()
            self.screen.blit(surf, rect)

        # Affiche le nombre de tours terminés
        lap_text = self.font.render(
            f"J1 : {model.completed_laps[1]}/{model.required_laps}    "
            f"J2 : {model.completed_laps[2]}/{model.required_laps}",
            True,
            COLOR_TEXT,
        )

        lap_rect = lap_text.get_rect(topleft=(10, 10))
        pygame.draw.rect(
            self.screen,
            COLOR_BG,
            lap_rect.inflate(12, 8),
        )
        self.screen.blit(lap_text, lap_rect)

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
            self.screen.blit(finish_text, finish_rect)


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
