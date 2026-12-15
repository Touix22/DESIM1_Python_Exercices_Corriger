import sys


def meme_case(joueur, objet):
    # TODO Comparer les deux positions et renvoyer un booléen.
    pass


def main():
    joueur = (2, 1)
    objets = [
        ("clé", (2, 1)),
        ("potion", (2, 3)),
        ("gemme", (0, 1)),
        ("or", (2, 1)),
        ("carte", (-1, 0)),
    ]

    # Des arguments permettent de choisir la position du joueur.
    if len(sys.argv) > 1:
        joueur = (int(sys.argv[1]), int(sys.argv[2]))

    # TODO Utiliser meme_case pour chaque objet et afficher les objets ramassés.
    # TODO Afficher le message prévu si aucun objet n'est ramassé.


if __name__ == "__main__":
    main()
