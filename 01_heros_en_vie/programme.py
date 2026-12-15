pv = int(input())
degats = int(input())

pv = max(0, pv - degats)
etat = "vivant" if pv > 0 else "KO"

print(f"PV: {pv}")
print(f"Etat: {etat}")
