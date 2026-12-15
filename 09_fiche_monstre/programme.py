monstre = {"nom": "Slime", "pv": 10, "attaque": 3}

premier_coup = int(input())
second_coup = int(input())

for coup in (premier_coup, second_coup):
    monstre["pv"] = max(0, monstre["pv"] - coup)

etat = "vivant" if monstre["pv"] > 0 else "KO"

print(f"Nom: {monstre['nom']}")
print(f"PV: {monstre['pv']}")
print(f"Attaque: {monstre['attaque']}")
print(f"Etat: {etat}")
