def deplacer(position, direction, largeur):
    if direction == "gauche" and position > 0:
        return position - 1
    if direction == "droite" and position < largeur - 1:
        return position + 1
    return position


def main():
    largeur = 10
    position = 0

    for _ in range(5):
        direction = input()
        position = deplacer(position, direction, largeur)
        print(f"Position: {position}")


if __name__ == "__main__":
    main()
