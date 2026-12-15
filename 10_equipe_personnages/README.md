# 10 — Une équipe de personnages

**Durée estimée** 25 min · **Notions** liste de dictionnaires, parcours, filtre simple

## Contrat

Complète `programme.py`. L’équipe fournie contient trois personnages, dans cet ordre.

```python
[
    {"nom": "Lina", "pv": 12},
    {"nom": "Noé", "pv": 0},
    {"nom": "Milo", "pv": 5},
]
```

Le programme ne lit aucune ligne sur l’entrée standard. Pour essayer une autre équipe, le code de départ accepte six arguments sous la forme `nom1 pv1 nom2 pv2 nom3 pv3`. Les noms sont non vides et les PV sont des entiers non négatifs.

Parcours l’équipe dans son ordre initial. Affiche une ligne pour chaque personnage qui a strictement plus de zéro PV, puis une ligne avec la somme de leurs PV. Un personnage à zéro PV est ignoré. Si toute l’équipe est à zéro PV, seule la ligne `Total PV: 0` s’affiche. Chaque ligne se termine par un retour à la ligne.

```text
Vivant: <nom> (<pv> PV)
Total PV: <total>
```

La première ligne du modèle se répète une fois par personnage vivant. La deuxième apparaît une seule fois à la fin.

## Exemple d’exécution

Depuis la racine, lance `python 10_equipe_personnages/programme.py`.

```text
Vivant: Lina (12 PV)
Vivant: Milo (5 PV)
Total PV: 17
```

Pour lancer les contrôles depuis la racine, utilise `python verifier.py 10`.
