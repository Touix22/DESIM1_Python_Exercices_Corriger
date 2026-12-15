import sys


sac = ["clé", "potion", "potion"]
objet_a_essayer = "torche"

# Des arguments permettent de choisir l'objet et le contenu initial du sac.
if len(sys.argv) > 1:
    objet_a_essayer = sys.argv[1]
    sac = sys.argv[2:]

sac.append("potion")
print(f"Apres ramassage: {sac}")

sac.remove("potion")
print(f"Apres utilisation: {sac}")

if objet_a_essayer in sac:
    sac.remove(objet_a_essayer)
print(f"Apres essai: {sac}")
