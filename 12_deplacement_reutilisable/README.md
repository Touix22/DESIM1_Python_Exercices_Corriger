# 12 — Un déplacement réutilisable

**Durée estimée** 25 min · **Notions** fonction et réemploi

## Contrat

Complète `deplacer(position, direction, largeur)` dans `programme.py`. `largeur` est un entier strictement positif. `position` est un entier entre `0` et `largeur - 1` inclus. `direction` vaut `gauche` ou `droite`.

Renvoie la nouvelle position sous forme d’entier après un déplacement d’une case dans la direction indiquée. Si le déplacement sort du niveau, renvoie la position de départ. Dans un niveau d’une seule case, les deux directions renvoient `0`. La fonction n’effectue ni saisie ni affichage.

Quand tu exécutes le fichier, reprends la situation de l’exercice 4. Le personnage part de la case `0` dans un couloir de largeur `10`. Lis cinq commandes sur l’entrée standard, une par ligne, sans invite de saisie. Appelle la fonction pour appliquer chaque commande et affiche `Position: <position>` sur une ligne terminée par un retour à la ligne, y compris si le personnage n’a pas bougé. La sortie contient exactement cinq lignes.

Le vérificateur importe aussi le fichier pour appeler la fonction avec d’autres largeurs et positions de départ. L’import ne doit déclencher ni saisie ni affichage. Conserve le bloc `if __name__ == "__main__"` fourni.

## Exemple d’exécution

Depuis la racine, lance `python 12_deplacement_reutilisable/programme.py` et saisis les cinq commandes.

Entrée

```text
gauche
droite
droite
gauche
droite
```

Sortie attendue

```text
Position: 0
Position: 1
Position: 2
Position: 1
Position: 2
```

Pour lancer les contrôles depuis la racine, utilise `python verifier.py 12`.
