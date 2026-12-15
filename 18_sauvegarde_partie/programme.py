import json
from pathlib import Path


def sauvegarder(partie, chemin):
    Path(chemin).write_text(json.dumps(partie), encoding="utf-8")


def recharger(chemin):
    return json.loads(Path(chemin).read_text(encoding="utf-8"))


def main():
    partie = {"nom": "Lina", "pv": 12, "niveau": 2}
    chemin = Path(__file__).resolve().with_name("partie.json")

    sauvegarder(partie, chemin)
    rechargee = recharger(chemin)

    print(f"Partie identique: {'oui' if rechargee == partie else 'non'}")


if __name__ == "__main__":
    main()
