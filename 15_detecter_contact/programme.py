import sys


def meme_case(joueur, objet):
    return joueur[0] == objet[0] and joueur[1] == objet[1]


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

    ramasse = False
    for nom, position in objets:
        if meme_case(joueur, position):
            print(f"Ramasse: {nom}")
            ramasse = True

    if not ramasse:
        print("Aucun objet")


if __name__ == "__main__":
    main()
