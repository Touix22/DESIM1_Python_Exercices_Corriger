import sys
from random import randint


# La commande peut fournir une case secrète pour reproduire une partie.
case_secrete = int(sys.argv[1]) if len(sys.argv) > 1 else randint(1, 20)
nombre_essais = 6

# TODO Lire une proposition à chaque tour et la comparer à la case secrète.
# TODO Afficher l'indice ou terminer la partie en cas de victoire.
# TODO Afficher la défaite si les essais sont épuisés.
