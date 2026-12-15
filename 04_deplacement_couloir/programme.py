largeur = 10
position = 0

for _ in range(5):
    commande = input()
    if commande == "gauche" and position > 0:
        position -= 1
    elif commande == "droite" and position < largeur - 1:
        position += 1
    print(f"Position: {position}")
