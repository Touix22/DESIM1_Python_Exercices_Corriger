# 01 — Le héros est-il encore en vie ?

**Durée estimée** 15 min · **Notions** `if`, `else`, comparaisons

## Contrat

Complète `programme.py`. Le programme lit deux entiers décimaux non négatifs sur l’entrée standard, à raison d’un entier par ligne. La première ligne contient `pv`, les points de vie avant le coup. La deuxième contient `degats`, les dégâts infligés. Les entrées fournies respectent ce format.

Soustrais les dégâts aux PV. Si le résultat est inférieur à zéro, ramène-le à zéro. Le héros est `vivant` si ses PV restants sont strictement positifs. À zéro PV, il est `KO`.

Affiche exactement deux lignes, chacune terminée par un retour à la ligne.

```text
PV: <pv_restants>
Etat: <etat>
```

Remplace `<pv_restants>` par l’entier obtenu et `<etat>` par `vivant` ou `KO`. Respecte la casse et l’espace unique après chaque deux-points. L’entrée est lue sans message d’invite et la sortie se limite aux deux lignes ci-dessus.

Un coup sans dégâts laisse les PV à leur valeur initiale. Un coup qui retire exactement tous les PV et un coup qui dépasse les PV donnent tous deux zéro. Un héros qui commence à zéro PV reste `KO`, même si les dégâts valent zéro.

## Exemple d’exécution

Depuis la racine, lance `python 01_heros_en_vie/programme.py` et saisis les deux valeurs en validant chaque ligne avec Entrée.

Entrée

```text
12
4
```

Sortie attendue

```text
PV: 8
Etat: vivant
```

Pour lancer les contrôles depuis la racine, utilise `python verifier.py 1`.
