# 02 — Un sort coûte-t-il trop cher ?

**Durée estimée** 20 min · **Notion** conditions enchaînées

## Contrat

Complète `programme.py`. Le programme lit deux lignes sur l’entrée standard. La première contient un entier décimal non négatif, le mana disponible. La seconde contient le nom du sort choisi. Les noms sont comparés exactement, en minuscules et sans accent. Une ligne vide, une majuscule ou un espace ajouté donne un choix inconnu.

| Sort | Coût en mana |
| --- | ---: |
| `etincelle` | 3 |
| `glace` | 5 |
| `tempete` | 8 |

Si le sort est connu et que le mana suffit, lance le sort et soustrais son coût. Le joueur peut dépenser tout son mana. Si le mana est insuffisant ou que le sort est inconnu, le mana reste identique.

Affiche exactement deux lignes, sans message d’invite. Termine chaque ligne par un retour à la ligne et respecte les espaces indiqués.

```text
Sort: <etat>
Mana: <mana_restant>
```

Remplace `<etat>` par `lance`, `mana insuffisant` ou `inconnu`. Remplace `<mana_restant>` par l’entier obtenu.

## Exemple d’exécution

Depuis la racine, lance `python 02_sort_et_mana/programme.py` et saisis les deux lignes.

Entrée

```text
9
glace
```

Sortie attendue

```text
Sort: lance
Mana: 4
```

Pour lancer les contrôles depuis la racine, utilise `python verifier.py 2`.
