# 03 — Nombre mystère, version trésor

**Durée estimée** 25 min · **Notions** `for`, conditions, arrêt de boucle

## Contrat

Complète `programme.py`. Le code de départ choisit au hasard une case secrète entre 1 et 20 inclus. Pour reproduire une partie, tu peux fournir la case secrète comme argument de la commande. Le vérificateur utilise cette option. Conserve ce mécanisme dans ton programme.

Le joueur entre jusqu’à six propositions sur l’entrée standard, à raison d’un entier par ligne. Les propositions et la case secrète sont toujours comprises entre 1 et 20 inclus. Une proposition répétée consomme un essai.

- Si la proposition est inférieure à la case secrète, affiche `plus haut`.
- Si elle est supérieure, affiche `plus bas`.
- Si elle est correcte, affiche `victoire` et termine immédiatement. Une victoire au sixième essai compte aussi.
- Après une sixième proposition incorrecte, affiche son indice, puis `defaite` et termine.

Chaque message occupe une ligne terminée par un retour à la ligne. Respecte les libellés, notamment `defaite` sans accent. La sortie se limite à ces messages, sans invite de saisie.

## Exemple d’exécution

Depuis la racine, lance `python 03_nombre_mystere/programme.py 14` et saisis les trois propositions.

Entrée

```text
9
17
14
```

Sortie attendue

```text
plus haut
plus bas
victoire
```

Pour une partie aléatoire, lance `python 03_nombre_mystere/programme.py`. Pour lancer les contrôles depuis la racine, utilise `python verifier.py 3`.
