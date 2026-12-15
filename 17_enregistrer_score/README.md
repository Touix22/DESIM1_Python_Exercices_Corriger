# 17 — Enregistrer un score

**Durée estimée** 30 min · **Notions** écriture en ajout, lecture, conversion

## Contrat

Complète `programme.py`. Le fichier `scores.txt` est fourni à côté du script, en UTF-8. Chaque ligne suit le format `nom;score` et se termine par un retour à la ligne. Le nom est non vide, sans point-virgule, et le score est un entier décimal non négatif. Le fichier peut être vide. Le programme ne lit aucune ligne sur l’entrée standard.

Ajoute la ligne `Lina;350` à la fin de `scores.txt` en mode ajout, avec un retour à la ligne. Conserve les lignes précédentes dans leur ordre. Chaque exécution ajoute une ligne, même si `Lina;350` est déjà présent.

Après l’ajout, relis le fichier entier. Cherche le score le plus élevé en comparant les entiers. En cas d’égalité, garde le premier joueur qui a atteint ce score dans le fichier. Affiche exactement une ligne terminée par un retour à la ligne.

```text
Meilleur: <nom>;<score>
```

Le vérificateur contrôle à la fois l’affichage et le contenu du fichier après l’ajout.

## Indice

Pour obtenir le nom et le score à partir d’une ligne lue, retire le retour à la ligne et découpe au point-virgule. Utilise ensuite `int` pour convertir le texte du score.

```python
nom, texte_score = ligne.rstrip("\r\n").split(";")
```

## Exemple d’exécution

Depuis la racine, lance `python 17_enregistrer_score/programme.py` avec le fichier fourni.

Affichage attendu

```text
Meilleur: Sam;420
```

Contenu attendu de `scores.txt` après la première exécution

```text
Milo;210
Sam;420
Noé;305
Lina;350
```

Pour lancer les contrôles depuis la racine, utilise `python verifier.py 17`.
