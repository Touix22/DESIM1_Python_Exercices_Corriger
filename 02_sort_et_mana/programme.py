cout_etincelle = 3
cout_glace = 5
cout_tempete = 8

mana = int(input())
sort = input()

if sort == "etincelle":
    cout = cout_etincelle
elif sort == "glace":
    cout = cout_glace
elif sort == "tempete":
    cout = cout_tempete
else:
    cout = None

if cout is None:
    etat = "inconnu"
elif mana >= cout:
    mana -= cout
    etat = "lance"
else:
    etat = "mana insuffisant"

print(f"Sort: {etat}")
print(f"Mana: {mana}")
