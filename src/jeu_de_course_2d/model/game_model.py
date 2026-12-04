import random #hasard
import math #pour calculer la distance entre une voiture et une banane
from constants import GameState, GRID_ROWS, GRID_COLS, TILE_SIZE
from model.voitures.f1_car import FormulaCar
from model.circuit import Circuit
from model.voitures.kart_car import Kart
from model.circuits.f1_circuit import F1Circuit
from model.circuits.snow_circuit import SnowCircuit
from model.effets.effet import Effet
from model.objets.objet import Objet #classe mere des objet
from model.objets.champignon import Champignon #un seul pour le moment
from model.objets.banane import Banane #objet banane
from model.effets.ralentissement import Ralentissement #effet donné quand on roule sur une banane
from model.objets.etoile import Etoile #objet étoile
from model.effets.invinsible import Invincible #pour savoir si un joueur a l'étoile

from model.textures.void_tile import VoidTile


class GameModel:
    """Gère le rendu du jeu à l'écran.
    """

    def __init__(self):
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.car_p1: FormulaCar | None = None
        self.car_p2: Kart | None = None
        self.selected_circuit = 0
        self.available_circuits = ["Prairie", "Hivernale"]

    def load_circuit(self, circuit_id: int) -> None:

        if circuit_id == 0:
            template = F1Circuit()

        elif circuit_id == 1:
            template = SnowCircuit()
        else:
            raise ValueError(f"Unknown circuit ID: {circuit_id}")

        self.circuit = Circuit(template.create())
        self.checkpoint_positions = getattr(template, "CHECKPOINT_POSITIONS", ())
        self.checkpoint_angles = getattr(template, "CHECKPOINT_ANGLES", {})
        self.boost_positions = getattr(template, "BOOST_POSITIONS", ())
        self.boost_directions = template.BOOST_DIRECTIONS
        self.item_box_positions = getattr(template, "ITEM_BOX_POSITIONS") #position des bloc objet du circuit, gettattr cherhce l'attribut ITEM... dans le circuit https://www.w3schools.com/python/ref_func_getattr.asp
        self.checkpoint_lines = template.CHECKPOINT_LINES
        self.checkpoint_line_angles = template.CHECKPOINT_LINE_ANGLES
        self.visited_checkpoints_p1: set[int] = set()
        self.visited_checkpoints_p2: set[int] = set()
        self.finish_position = getattr(template, "FINISH_POSITION", None)
        self.finish_line = template.FINISH_LINE
        self.required_laps = getattr(template, "REQUIRED_LAPS", 3)
        # Chaque joueur possède son compteur et son état de passage.
        self.completed_laps = {1: 0, 2: 0}
        self.was_on_finish = {1: False, 2: False}
        self.winners = []
        self.race_finished = False
        self.start_angle = getattr(template, "START_ANGLE", 0.0)
        self.start_positions = template.START_POSITIONS
        self.spawn_car(template.START_POSITIONS[0], template.START_POSITIONS[1])
        self.effets_actifs = {1: [], 2:[]} #dictio avec clé = numéro joueur et valeur = effets en cours
        self.objet_detenu = {1: None, 2: None} #None car par défaut aucun objet détenu
        self.bananes = [] #bananes posées sur la piste, vide au début de chaque course

    def spawn_car(self, start_position_p1: tuple[int, int], start_position_p2: tuple[int, int]) -> None:
        col_p1, row_p1 = start_position_p1
        col_p2, row_p2 = start_position_p2
        self.car_p1 = FormulaCar(col_p1, row_p1)
        self.car_p2 = Kart(col_p2, row_p2)
        self.car_p1.angle = self.start_angle
        self.car_p2.angle = self.start_angle

        self.respawn_p1 = (
            self.car_p1.x,
            self.car_p1.y,
            self.start_angle
        )

        self.respawn_p2 = (
            self.car_p2.x,
            self.car_p2.y,
            self.start_angle
        )
############################################################################################
    def utiliser_objet(self, joueur:int) -> None:
        """Le joueur utilise l'objet qu'il tient s'il en a un"""
        if self.race_finished:
            return
        objet = self.objet_detenu[joueur]
        if objet is None:
            return
        self.objet_detenu[joueur] = None
        objet.utiliser(self, joueur)
############################################################################################
    def tirer_objet(self) -> Objet:
        """Tire un objet au hasard selon les proba"""
        objet_possible = [Champignon, Banane,Etoile]#la liste des objets parmi laquelle on va tirer au hasard
        proba = [50,35,15]#proba de chaque objet dans l'ordre de objet_possible
        classe_choisie = random.choices(objet_possible, weights=proba)[0] #choices renvoie une liste donc on fait en gros choices[0] pour prendre le première élément
        return classe_choisie() #() pour creer l'obj à partir de la classe sinon renvoie la classe elle même
############################################################################################
    def ajouter_effet(self, joueur: int, effet: Effet) -> None:
        """Donne un effet à un joueur (1 ou 2)"""
        if joueur ==1:
            car = self.car_p1
        else:
            car = self.car_p2
        effet.debut(car)
        self.effets_actifs[joueur].append(effet)
    def est_invincible(self, joueur: int) -> bool:
        """Renvoie True si le joueur a un effet Invincible (étoile) actif"""
        for effet in self.effets_actifs[joueur]: #parcourt les effets en cours du joueur
            if isinstance(effet, Invincible): #cet effet est-il un Invincible ?
                return True #oui on a trouve, on s'arrete tout de suite
        return False #on a tout parcouru sans trouver pas invincible
    
    def appliquer_effet(self, joueur:int, car) -> None:
        """Fait agir les effet d'un joueur pendant une image et retire les terminés"""
        encore_actifs = []

        for effet in self.effets_actifs[joueur]:
            effet.maj(car)
            effet.tic()
            if effet.est_fini():
                effet.fin(car)
            else:
                encore_actifs.append(effet)
        self.effets_actifs[joueur] = encore_actifs
######################################################################################################
    def update(self) -> None:
        """Met à jour les objets du jeu."""

        if self.state != GameState.RACING or self.circuit is None:
            return

        if self.race_finished:
            return

        for player_id, car, respawn_attr, visited_checkpoints in (
            (1, self.car_p1, "respawn_p1", self.visited_checkpoints_p1),
            (2, self.car_p2, "respawn_p2", self.visited_checkpoints_p2),
        ):

            if car is None:
                continue

            # Surface actuelle
            current_tile = self.circuit.get_tile_at_pixel(
                car.x,
                car.y
            )

            if current_tile is not None:
                car.update_surface(current_tile)
            #Effets actifs :
            self.appliquer_effet(player_id, car)

            # Déplacement
            car.update_position()

            # Nouvelle tuile après déplacement
            current_tile = self.circuit.get_tile_at_pixel(
                car.x,
                car.y
            )

            # Hors piste
            if current_tile is None or isinstance(current_tile, VoidTile):
                respawn_x, respawn_y, respawn_angle = getattr(self, respawn_attr)
                
                car.x = respawn_x
                car.y = respawn_y
                car.angle = respawn_angle
                car.vx = 0.0
                car.vy = 0.0
                car.drift_angle = 0.0

                continue

            # Checkpoint
            position = (current_tile.col, current_tile.row)

            for checkpoint_id, line in enumerate(self.checkpoint_lines):
                if position in line:
                    visited_checkpoints.add(checkpoint_id)
                    col, row = line[len(line) // 2]
                    setattr(self, respawn_attr,(col * TILE_SIZE + TILE_SIZE // 2, row * TILE_SIZE + TILE_SIZE // 2, self.checkpoint_line_angles[checkpoint_id]))

            # Boost
            if (current_tile.col, current_tile.row) in self.boost_positions:
                for _ in range(4):
                    car.accelerate()
            #Bloc d'objet
            if (current_tile.col, current_tile.row) in self.item_box_positions: #la voiture est sur un bloc objet
                if self.objet_detenu[player_id] is None: #seulement si pas d'objet détenu
                    self.objet_detenu[player_id] = self.tirer_objet() #on lui fait tirer un objet

            # Banane
            for banane in self.bananes:
                if math.hypot(car.x - banane.x, car.y - banane.y) < 20:
                    self.bananes.remove(banane) #la banane disparaît dans tous les cas
                    if not self.est_invincible(player_id): #seulement si le joueur n'a pas l'étoile
                        self.ajouter_effet(player_id, Ralentissement())
                    break
        
        for player_id, car, visited_checkpoints in (
            (1, self.car_p1, self.visited_checkpoints_p1),
            (2, self.car_p2, self.visited_checkpoints_p2),
        ):
            if car is None:
                continue

            current_tile = self.circuit.get_tile_at_pixel(car.x, car.y)
            on_finish = (
                current_tile is not None
                and (current_tile.col, current_tile.row) in self.finish_line
            )

            # Compte un seul tour lors de l'entrée sur la ligne.
            if on_finish and not self.was_on_finish[player_id]:
                if len(visited_checkpoints) == len(self.checkpoint_lines):
                    self.completed_laps[player_id] += 1
                    visited_checkpoints.clear()
                    
                    col, row = self.start_positions[player_id - 1]
                    setattr(
                        self,
                        f"respawn_p{player_id}",
                        (
                            col * TILE_SIZE + TILE_SIZE // 2,
                            row * TILE_SIZE + TILE_SIZE // 2,
                            self.start_angle,
                        ),
                    )

                    if self.completed_laps[player_id] >= self.required_laps:
                        self.winners.append(player_id)

            self.was_on_finish[player_id] = on_finish

        # Termine la course après avoir vérifié les deux joueurs.
        if self.winners:
            self.race_finished = True

            for car in (self.car_p1, self.car_p2):
                if car is not None:
                    car.vx = 0.0
                    car.vy = 0.0