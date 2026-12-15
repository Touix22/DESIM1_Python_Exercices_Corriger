def subir_degats(pv, degats):
    return max(0, pv - degats)


def main():
    coups = [(12, 4), (5, 8), (9, 0)]
    for pv, degats in coups:
        print(f"PV: {subir_degats(pv, degats)}")


if __name__ == "__main__":
    main()
