# 07 — Le sac à dos

**Durée estimée** 20 min · **Notions** liste, appartenance, suppression

## Contrat

Complète `programme.py`. Le sac initial contient `['clé', 'potion', 'potion']` et l’objet à essayer d’utiliser à la fin est `torche`. Le programme ne lit aucune ligne sur l’entrée standard. Pour un autre essai, le premier argument de la commande donne l’objet à essayer et les arguments suivants donnent le contenu initial du sac dans l’ordre. Si seul l’objet à essayer est fourni, le sac commence vide. Les noms sont composés de lettres minuscules, accents compris.

Effectue les trois actions dans l’ordre.

1. Ramasse une `potion` et ajoute-la à la fin du sac.
2. Utilise une `potion` en retirant sa première occurrence.
3. Essaie d’utiliser l’objet indiqué. S’il est présent, retire sa première occurrence. S’il est absent, garde le sac tel quel.

Affiche le sac après chacune des trois actions. Chaque ligne se termine par un retour à la ligne. Affiche la liste comme le fait `print` en Python, avec des crochets, des apostrophes autour des noms et une virgule suivie d’un espace entre les éléments. Un sac vide s’affiche `[]`.

```text
Apres ramassage: <sac>
Apres utilisation: <sac>
Apres essai: <sac>
```

## Exemple d’exécution

Depuis la racine, lance `python 07_sac_a_dos/programme.py`.

```text
Apres ramassage: ['clé', 'potion', 'potion', 'potion']
Apres utilisation: ['clé', 'potion', 'potion']
Apres essai: ['clé', 'potion', 'potion']
```

Pour lancer les contrôles depuis la racine, utilise `python verifier.py 7`.
