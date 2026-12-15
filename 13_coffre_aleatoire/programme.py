import random


objets = ["or", "potion", "gemme"]


def ouvrir_coffre():
    return random.choice(objets)


def main():
    quantites = {}
    for _ in range(10):
        objet = ouvrir_coffre()
        quantites[objet] = quantites.get(objet, 0) + 1

    for objet in objets:
        print(f"{objet}: {quantites.get(objet, 0)}")


if __name__ == "__main__":
    main()
