# 08 — Combien de chaque objet ?

**Durée estimée** 25 min · **Notions** dictionnaire, comptage

## Contrat

Complète `programme.py`. La liste fournie est `['bois', 'pierre', 'bois', 'or', 'bois']`. Le programme ne lit aucune ligne sur l’entrée standard. Pour essayer une autre liste, lance le programme avec l’option `--objets` suivie des noms des objets. L’option seule fournit une liste vide. Les noms sont composés de lettres minuscules, accents compris.

Construis un dictionnaire qui associe chaque nom au nombre de fois où il apparaît. Les clés doivent suivre l’ordre de première apparition des noms dans la liste. Une liste vide donne un dictionnaire vide.

Affiche exactement une ligne terminée par un retour à la ligne, au format obtenu en affichant le dictionnaire avec `print`. Les noms sont écrits entre apostrophes et les quantités sont des entiers. Le dictionnaire vide s’affiche `{}`.

## Exemple d’exécution

Depuis la racine, lance `python 08_quantites_objets/programme.py`.

```text
{'bois': 3, 'pierre': 1, 'or': 1}
```

La commande `python 08_quantites_objets/programme.py --objets or pierre or` donne le résultat suivant.

```text
{'or': 2, 'pierre': 1}
```

Pour lancer les contrôles depuis la racine, utilise `python verifier.py 8`.
