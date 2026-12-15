import sys


def attaquer(cible, degats):
    # TODO Modifier les PV de la cible sans descendre sous zéro.
    pass


def main():
    lina = {"nom": "Lina", "pv": 12, "attaque": 4}
    slime = {"nom": "Slime", "pv": 9, "attaque": 3}

    # Des arguments permettent d'essayer d'autres PV et dégâts.
    if len(sys.argv) > 1:
        lina["pv"], lina["attaque"], slime["pv"], slime["attaque"] = map(int, sys.argv[1:])

    # TODO Jouer au plus quatre tours en utilisant attaquer.
    # TODO Afficher le bilan de chaque tour et l'issue finale du duel.


if __name__ == "__main__":
    main()
