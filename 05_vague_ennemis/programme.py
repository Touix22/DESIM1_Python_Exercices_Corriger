import sys


pv = 15
attaques = [3, 5, 2, 8]

# Des arguments permettent d'essayer une autre vague avec le même programme.
if len(sys.argv) > 1:
    pv = int(sys.argv[1])
    attaques = [int(degats) for degats in sys.argv[2:]]

attaques_subies = 0

# TODO Parcourir les attaques tant que le héros peut en recevoir.
# TODO Mettre à jour les PV et compter chaque attaque subie.
# TODO Afficher les PV finaux et le nombre d'attaques subies.
