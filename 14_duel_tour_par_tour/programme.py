import sys


def attaquer(cible, degats):
    cible["pv"] = max(0, cible["pv"] - degats)


def main():
    lina = {"nom": "Lina", "pv": 12, "attaque": 4}
    slime = {"nom": "Slime", "pv": 9, "attaque": 3}

    # Des arguments permettent d'essayer d'autres PV et dégâts.
    if len(sys.argv) > 1:
        lina["pv"], lina["attaque"], slime["pv"], slime["attaque"] = map(int, sys.argv[1:])

    for tour in range(1, 5):
        attaquer(slime, lina["attaque"])
        if slime["pv"] > 0:
            attaquer(lina, slime["attaque"])
        print(f"Tour {tour}: Lina {lina['pv']} PV, Slime {slime['pv']} PV")
        if lina["pv"] == 0 or slime["pv"] == 0:
            break

    if slime["pv"] == 0:
        print("Issue: Lina")
    elif lina["pv"] == 0:
        print("Issue: Slime")
    else:
        print("Issue: nul")


if __name__ == "__main__":
    main()
