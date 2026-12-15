# 04 — Déplacer un personnage dans un couloir

**Durée estimée** 20 min · **Notions** boucle, état, bornes

## Contrat

Complète `programme.py`. Le personnage commence en case `0` dans un couloir de 10 cases numérotées de `0` à `9`. Lis exactement cinq commandes sur l’entrée standard, une par ligne. Les données fournies contiennent uniquement `gauche` et `droite`, écrits en minuscules.

`gauche` déplace le personnage d’une case vers `0` et `droite` d’une case vers `9`. Un déplacement qui sortirait du couloir laisse le personnage sur sa case. Il compte quand même parmi les cinq commandes. Depuis la case `0`, cinq commandes permettent d’atteindre au plus la case `5`. La borne droite reste la case `9`.

Après chacune des cinq commandes, affiche la position actualisée, y compris si le personnage est resté sur place. Chaque ligne suit le format ci-dessous et se termine par un retour à la ligne. Affiche uniquement ces cinq lignes, sans invite de saisie.

```text
Position: <position>
```

## Exemple d’exécution

Depuis la racine, lance `python 04_deplacement_couloir/programme.py` et saisis les cinq commandes.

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

Pour lancer les contrôles depuis la racine, utilise `python verifier.py 4`.
