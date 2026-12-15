from pathlib import Path


dossier = Path(__file__).resolve().parent
carte = (dossier / "niveau.txt").read_text(encoding="utf-8").splitlines()
fichier_resultat = dossier / "resultat.txt"

# TODO Parcourir les lignes de la carte pour compter les murs et repérer le joueur.
# TODO Écrire les deux lignes du contrat dans fichier_resultat.
