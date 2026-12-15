import sys


objets = ["bois", "pierre", "bois", "or", "bois"]

# L'option --objets permet d'essayer une autre liste.
if sys.argv[1:2] == ["--objets"]:
    objets = sys.argv[2:]

quantites = {}

# TODO Parcourir les objets et mettre à jour le nombre associé à chaque nom.
# TODO Afficher le dictionnaire des quantités.
