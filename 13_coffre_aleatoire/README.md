# 13 — Le coffre aléatoire

**Durée estimée** 25 min · **Notions** fonction, `random.choice`, dictionnaire

## Contrat

Complète `ouvrir_coffre()` dans `programme.py`. La fonction appelle `random.choice` une fois sur les trois objets fournis (`or`, `potion`, `gemme`) et renvoie le nom tiré sous forme de chaîne. Elle ne prend aucun paramètre et n’affiche rien. Chaque ouverture utilise les mêmes trois objets possibles, de sorte qu’un objet puisse apparaître plusieurs fois de suite.

Quand tu exécutes le fichier, appelle la fonction dix fois et compte les résultats dans un dictionnaire. Le programme ne lit aucune ligne sur l’entrée standard. Affiche exactement ces trois lignes, dans cet ordre, chacune terminée par un retour à la ligne.

```text
or: <quantite>
potion: <quantite>
gemme: <quantite>
```

Chaque quantité est un entier. Affiche `0` pour un objet jamais tiré. Les trois quantités totalisent `10`. Le vérificateur importe la fonction et contrôle aussi le programme avec des tirages imposés. L’import ne doit déclencher ni saisie ni affichage. Conserve le bloc `if __name__ == "__main__"` fourni.

## Exemple d’exécution

Depuis la racine, lance `python 13_coffre_aleatoire/programme.py`. Les quantités varient d’une partie à l’autre. Voici une sortie possible.

```text
or: 4
potion: 4
gemme: 2
```

Pour lancer les contrôles depuis la racine, utilise `python verifier.py 13`.
