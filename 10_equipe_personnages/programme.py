import sys


equipe = [
    {"nom": "Lina", "pv": 12},
    {"nom": "Noé", "pv": 0},
    {"nom": "Milo", "pv": 5},
]

# Des arguments permettent d'essayer une autre équipe de trois personnages.
if len(sys.argv) > 1:
    arguments = sys.argv[1:]
    equipe = [
        {"nom": nom, "pv": int(pv)}
        for nom, pv in zip(arguments[::2], arguments[1::2])
    ]

total_pv = 0

for personnage in equipe:
    if personnage["pv"] > 0:
        print(f"Vivant: {personnage['nom']} ({personnage['pv']} PV)")
        total_pv += personnage["pv"]

print(f"Total PV: {total_pv}")
