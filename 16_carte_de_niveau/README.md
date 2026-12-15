# 16 — Lire une carte de niveau

**Durée estimée** 25 min · **Notion** lecture et écriture d’un fichier texte

## Contrat

Complète `programme.py`. Le programme lit `niveau.txt` en UTF-8 dans le dossier du script. La carte contient exactement cinq lignes de même largeur, avec au moins une case par ligne. Chaque caractère représente une case. `.` désigne une case libre, `#` un mur et `P` le joueur. La carte contient exactement un `P`. La dernière ligne peut se terminer par un retour à la ligne. Les fichiers fournis respectent ces règles.

Compte tous les `#` et trouve les coordonnées de `P`. Le coin supérieur gauche est `(0, 0)`. `x` est le numéro de colonne et augmente vers la droite. `y` est le numéro de ligne et augmente vers le bas. Un joueur en bordure, une carte sans mur et une carte d’une seule colonne sont valides.

Crée ou remplace `resultat.txt` en UTF-8 dans le même dossier. Écris exactement deux lignes, chacune terminée par un retour à la ligne.

```text
Murs: <nombre>
Joueur: <x>,<y>
```

Remplace les valeurs entre chevrons par les entiers calculés. Respecte la casse et l’espace unique après chaque deux-points. La virgule entre les coordonnées est sans espaces. Le vérificateur lit uniquement le fichier résultat pour contrôler ces valeurs.

## Exemple d’exécution

Depuis la racine, lance `python 16_carte_de_niveau/programme.py`. Avec le fichier `niveau.txt` fourni, qui contient la carte suivante, le programme doit créer le `resultat.txt` présenté ci-dessous.

`niveau.txt`

```text
..#....
.#...#.
....P..
#...#..
......#
```

`resultat.txt` attendu

```text
Murs: 6
Joueur: 4,2
```

Pour lancer les contrôles depuis la racine, utilise `python verifier.py 16`.
