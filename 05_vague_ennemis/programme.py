import sys


pv = 15
attaques = [3, 5, 2, 8]

if len(sys.argv) > 1:
    pv = int(sys.argv[1])
    attaques = [int(degats) for degats in sys.argv[2:]]

attaques_subies = 0

for degats in attaques:
    if pv == 0:
        break
    pv = max(0, pv - degats)
    attaques_subies += 1

print(f"PV: {pv}")
print(f"Attaques: {attaques_subies}")
