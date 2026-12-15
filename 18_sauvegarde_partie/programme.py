import json
from pathlib import Path


def sauvegarder(partie, chemin):
    # TODO Écrire la partie en JSON dans le fichier indiqué.
    pass


def recharger(chemin):
    # TODO Lire le fichier JSON et renvoyer le dictionnaire.
    pass


def main():
    partie = {"nom": "Lina", "pv": 12, "niveau": 2}
    chemin = Path(__file__).resolve().with_name("partie.json")

    # TODO Sauvegarder la partie puis la recharger avec les deux fonctions.
    # TODO Comparer les dictionnaires et afficher le résultat.


if __name__ == "__main__":
    main()
