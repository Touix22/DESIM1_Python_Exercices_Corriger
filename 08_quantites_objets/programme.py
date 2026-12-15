import sys


objets = ["bois", "pierre", "bois", "or", "bois"]

# L'option --objets permet d'essayer une autre liste.
if sys.argv[1:2] == ["--objets"]:
    objets = sys.argv[2:]

quantites = {}

for objet in objets:
    quantites[objet] = quantites.get(objet, 0) + 1

print(quantites)
