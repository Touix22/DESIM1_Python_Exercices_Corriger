import sys


scores = [120, 450, 300, 450, 90]

# Des arguments permettent d'essayer un autre historique.
if len(sys.argv) > 1:
    scores = [int(score) for score in sys.argv[1:]]

# TODO Afficher le dernier score, le meilleur et le classement demandé.
# TODO Conserver l'ordre des parties dans la liste scores.

nouveau_score = int(input())

# TODO Ajouter la nouvelle partie et afficher l'historique actualisé.
