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

# TODO Parcourir l'équipe et afficher les personnages vivants.
# TODO Cumuler leurs PV et afficher le total.
