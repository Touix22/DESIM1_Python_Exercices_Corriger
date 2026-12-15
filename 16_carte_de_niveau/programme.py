from pathlib import Path

DOSSIER = Path(__file__).resolve().parent


def lire_carte(nom):
    return (DOSSIER / nom).read_text(encoding="utf-8").splitlines()


def compter_murs(carte):
    return sum(ligne.count("#") for ligne in carte)


def trouver_joueur(carte):
    for y, ligne in enumerate(carte):
        if "P" in ligne:
            return ligne.index("P"), y
    raise ValueError("Aucun joueur sur la carte.")


def main():
    carte = lire_carte("niveau.txt")
    x, y = trouver_joueur(carte)
    contenu = f"Murs: {compter_murs(carte)}\nJoueur: {x},{y}\n"
    (DOSSIER / "resultat.txt").write_text(contenu, encoding="utf-8")


if __name__ == "__main__":
    main()
