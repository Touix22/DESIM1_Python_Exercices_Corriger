# Exercices Python DESIM1

Chaque exercice contient son énoncé et un `programme.py` à compléter et à exécuter directement. Le vérificateur utilise la bibliothèque standard de Python 3.

| Exercice | Vérification depuis la racine |
| --- | --- |
| [01 — Le héros est-il encore en vie ?](01_heros_en_vie/README.md) | `python verifier.py 1` |
| [16 — Lire une carte de niveau](16_carte_de_niveau/README.md) | `python verifier.py 16` |

Le vérificateur affiche le résultat de chaque cas et renvoie un code de sortie non nul si un cas échoue. Il lance une copie du programme dans un nouveau dossier temporaire à chaque essai, avec un délai de cinq secondes par exécution. Pour l’exercice 16, il y prépare `niveau.txt` et attend que le programme crée `resultat.txt`. Les fichiers du dossier de l’exercice restent disponibles pour les essais manuels.

## Conventions retenues

- **Exercice 1.** Les deux entiers arrivent sur deux lignes, dans l’ordre PV puis dégâts. Des libellés fixes distinguent les deux lignes de sortie. Les données fournies sont non négatives et zéro PV correspond toujours à `KO`.
- **Exercice 16.** Le fichier résultat tient lieu d’affichage pour le contrôle. Seuls le nombre de murs et les coordonnées sont demandés dans ce fichier. La carte est rectangulaire, sa largeur peut varier entre les essais et elle contient un seul joueur. Les coordonnées commencent à zéro, dans l’ordre colonne puis ligne. Le programme utilise des fichiers situés à côté du script, ce qui permet aussi de le lancer depuis la racine.
- **Comparaison.** Les fins de ligne LF et CRLF sont acceptées. Le retour à la ligne final est obligatoire et les autres caractères doivent correspondre exactement au contrat.
