from pathlib import Path


fichier_scores = Path(__file__).resolve().with_name("scores.txt")
ligne_a_ajouter = "Lina;350\n"

with open(fichier_scores, "a", encoding="utf-8") as f:
    f.write(ligne_a_ajouter)

meilleur_nom = None
meilleur_score = -1
with open(fichier_scores, "r", encoding="utf-8") as f:
    for ligne in f:
        if not ligne.strip():
            continue
        nom, texte_score = ligne.rstrip("\r\n").split(";")
        score = int(texte_score)
        if score > meilleur_score:
            meilleur_nom, meilleur_score = nom, score

print(f"Meilleur: {meilleur_nom};{meilleur_score}")
