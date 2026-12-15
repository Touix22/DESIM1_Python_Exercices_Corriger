# 09 — La fiche d’un monstre

**Durée estimée** 15 min · **Notions** lecture et modification d’un dictionnaire

## Contrat

Complète `programme.py`. Le monstre est donné par `{'nom': 'Slime', 'pv': 10, 'attaque': 3}`. Lis les dégâts des deux coups sur l’entrée standard, avec un entier décimal non négatif par ligne, sans invite de saisie.

Applique les coups dans l’ordre en mettant à jour la valeur associée à la clé `pv` après chaque coup. Ramène les PV à zéro si les dégâts atteignent ou dépassent les PV disponibles. Lis les deux coups même si le premier met le monstre KO. Un coup de zéro dégât laisse les PV identiques. Le nom et la valeur d’attaque sont ceux de la fiche du monstre.

Affiche exactement quatre lignes, chacune terminée par un retour à la ligne, en respectant les libellés, leur casse et l’espace unique après chaque deux-points. L’état vaut `vivant` si les PV sont strictement positifs et `KO` à zéro PV.

```text
Nom: <nom>
PV: <pv_restants>
Attaque: <attaque>
Etat: <etat>
```

## Exemple d’exécution

Depuis la racine, lance `python 09_fiche_monstre/programme.py` et saisis les deux valeurs.

Entrée

```text
2
5
```

Sortie attendue

```text
Nom: Slime
PV: 3
Attaque: 3
Etat: vivant
```

Pour lancer les contrôles depuis la racine, utilise `python verifier.py 9`.
