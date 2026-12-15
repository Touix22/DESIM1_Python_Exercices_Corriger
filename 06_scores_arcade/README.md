# 06 — Les meilleurs scores de l’arcade

**Durée estimée** 20 min · **Notions** liste, ajout, tri

## Contrat

Complète `programme.py`. L’historique fourni est `[120, 450, 300, 450, 90]`, du score le plus ancien au plus récent. Si des scores sont passés en arguments de la commande, le code de départ les utilise comme historique à la place de cette liste. L’historique contient au moins un score. Le programme lit ensuite le score de la nouvelle partie sur une ligne de l’entrée standard. Tous les scores sont des entiers non négatifs.

Affiche le dernier score de l’historique, son meilleur score et ses trois meilleurs scores par ordre décroissant. Deux scores égaux occupent deux places. Si l’historique compte moins de trois scores, affiche tous les scores disponibles dans ce classement. Ajoute ensuite le nouveau score à la fin de l’historique et affiche la liste obtenue dans l’ordre des parties.

Affiche exactement les quatre lignes suivantes, sans invite de saisie. Termine chaque ligne par un retour à la ligne. Les deux listes suivent le format de `print` en Python, avec des crochets et une virgule suivie d’un espace entre les éléments.

```text
Dernier: <score>
Meilleur: <score>
Top: <liste des trois meilleurs scores>
Scores: <historique après ajout>
```

## Exemple d’exécution

Depuis la racine, lance `python 06_scores_arcade/programme.py`.

Entrée

```text
500
```

Sortie attendue

```text
Dernier: 90
Meilleur: 450
Top: [450, 450, 300]
Scores: [120, 450, 300, 450, 90, 500]
```

Pour lancer les contrôles depuis la racine, utilise `python verifier.py 6`.
