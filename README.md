# Projet-Python-M1
Projet de 2026 dans le cadre de l'UE "Programmation objet en Python" du Master Systèmes Intelligents de Sorbonne Université. Le but est de coder un jeu vidéo de course inspiré de jeux tels que Mario Kart et Trackmania. Le jeu est en 2D en vu de dessus fait pour 2 joueurs en local sur un même clavier. Des boosts et objets sont disponibles pour pimenter les parties. Il faudra obligatoirement passer les checkpoints pour valider un tour. Bonnes courses !

## Prérequis

- Python 3
- pip

## Installation

1. Cloner le dépôt
    ```sh
    git clone https://github.com/Loan-std/Projet-Python-M1.git
    ```

2. Créer un environnement virtuel

3. Installer les dépendances
    ```sh
    pip install -r requirements.txt
    ```

## Utilisation

```sh
python src/jeu_de_course_2d/main.py
```

### Commandes des joueurs

- **Joueur 1** : Formule 1
  - `↑` : avancer
  - `←` : tourner à gauche
  - `↓` : reculer
  - `→` : tourner à droite
  - `Enter` : utiliser un objet

- **Joueur 2** : Kart
  - `Z` : avancer
  - `Q` : tourner à gauche
  - `S` : reculer
  - `D` : tourner à droite
  - `Space` : utiliser un objet
  

## Utilisation de l'intelligence artificielle

Certaines parties de ce projet ont bénéficié de l'utilisation d'outils de type LLM dans le cadre de l'assistance à la programmation (principalement pour les sprites d'objets et des voitures, l'aide à la physique des véhicules et l'aide au débogage) ou à la rédaction de docstrings.\
L'ensemble des choix de conception, du développement, des tests et de la validation du projet a néanmoins été réalisé et vérifié par les membres du projet. Les auteurs restent entièrement responsables du contenu du code source ainsi que des documents associés.\
L'utilisation de l'IA a été effectuée comme outil d'aide à l'apprentissage et au développement, conformément aux consignes pédagogiques de l'UE.

## Contributeurs et contributrices

- Adda Yanis (Yanis-ADDA)
- Arçon Maïwenn (Loan-std)
- Ren Manyi (manyiren9-svg)
