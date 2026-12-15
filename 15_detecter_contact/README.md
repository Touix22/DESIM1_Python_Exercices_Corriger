# 15 — Détecter un contact

**Durée estimée** 25 min · **Notions** fonction booléenne, tuples, parcours

## Contrat

Complète `meme_case(joueur, objet)` dans `programme.py`. Les deux paramètres sont des tuples `(x, y)` d’entiers, qui peuvent être négatifs. Renvoie le booléen `True` si les deux coordonnées correspondent, et `False` sinon. Avoir seulement le même `x` ou le même `y` ne suffit pas. La fonction n’affiche rien.

Le joueur commence en `(2, 1)`. La liste fournie contient cinq éléments de la forme `(nom, position)`. Le programme ne lit aucune ligne sur l’entrée standard. Pour essayer une autre position, le code de départ accepte deux arguments `x y`.

Parcours la liste dans l’ordre et appelle `meme_case` pour chaque objet. Affiche `Ramasse: <nom>` pour chaque objet sur la case du joueur, y compris si plusieurs objets partagent cette case. Si aucun objet ne correspond, affiche uniquement `Aucun objet`. Termine chaque ligne par un retour à la ligne.

Le vérificateur importe aussi `meme_case` pour l’appeler avec d’autres positions. Conserve le bloc `if __name__ == "__main__"` pour que l’import ne déclenche aucun affichage.

## Exemple d’exécution

Depuis la racine, lance `python 15_detecter_contact/programme.py`.

```text
Ramasse: clé
Ramasse: or
```

Pour lancer les contrôles depuis la racine, utilise `python verifier.py 15`.
