# Exercices Python DESIM1

Chaque exercice contient son énoncé et un `programme.py` à compléter et à exécuter directement. Le vérificateur utilise la bibliothèque standard de Python 3.

| Exercice | Vérification depuis la racine |
| --- | --- |
| [01 — Le héros est-il encore en vie ?](01_heros_en_vie/README.md) | `python verifier.py 1` |
| [02 — Un sort coûte-t-il trop cher ?](02_sort_et_mana/README.md) | `python verifier.py 2` |
| [03 — Nombre mystère, version trésor](03_nombre_mystere/README.md) | `python verifier.py 3` |
| [04 — Déplacer un personnage dans un couloir](04_deplacement_couloir/README.md) | `python verifier.py 4` |
| [05 — La vague d’ennemis](05_vague_ennemis/README.md) | `python verifier.py 5` |
| [06 — Les meilleurs scores de l’arcade](06_scores_arcade/README.md) | `python verifier.py 6` |
| [07 — Le sac à dos](07_sac_a_dos/README.md) | `python verifier.py 7` |
| [08 — Combien de chaque objet ?](08_quantites_objets/README.md) | `python verifier.py 8` |
| [09 — La fiche d’un monstre](09_fiche_monstre/README.md) | `python verifier.py 9` |
| [10 — Une équipe de personnages](10_equipe_personnages/README.md) | `python verifier.py 10` |
| [11 — Une fonction de dégâts](11_fonction_degats/README.md) | `python verifier.py 11` |
| [12 — Un déplacement réutilisable](12_deplacement_reutilisable/README.md) | `python verifier.py 12` |
| [13 — Le coffre aléatoire](13_coffre_aleatoire/README.md) | `python verifier.py 13` |
| [14 — Un duel au tour par tour très court](14_duel_tour_par_tour/README.md) | `python verifier.py 14` |
| [15 — Détecter un contact](15_detecter_contact/README.md) | `python verifier.py 15` |
| [16 — Lire une carte de niveau](16_carte_de_niveau/README.md) | `python verifier.py 16` |
| [17 — Enregistrer un score](17_enregistrer_score/README.md) | `python verifier.py 17` |
| [18 — Sauvegarder et reprendre une partie](18_sauvegarde_partie/README.md) | `python verifier.py 18` |

Pour vérifier tous les exercices, lance `python verifier.py all` depuis la racine. Le bilan final compte un exercice comme réussi lorsque tous ses cas passent. Sous Windows, tu peux aussi lancer `py -E verifier.py all`.

Le vérificateur affiche le résultat de chaque cas et renvoie un code de sortie non nul si un cas échoue. Il exécute ou importe une copie du programme dans un nouveau processus et un nouveau dossier temporaire à chaque essai, avec un délai de cinq secondes. Pour les exercices 16 à 18, il y prépare les fichiers nécessaires et contrôle ceux que le programme crée ou modifie. Les fichiers des dossiers d’exercice servent aux essais manuels.

Sous Windows, tu peux aussi utiliser `py -E` à la place de `python`, par exemple `py -E verifier.py 3`. L’option `-E` ignore notamment `PYTHONHOME` et `PYTHONPATH`, qui peuvent mélanger des fichiers de plusieurs installations de Python. Le vérificateur applique la même option aux programmes qu’il lance.

## Conventions retenues

- **Exercice 1.** Les deux entiers arrivent sur deux lignes, dans l’ordre PV puis dégâts. Des libellés fixes distinguent les deux lignes de sortie. Les données fournies sont non négatives et zéro PV correspond toujours à `KO`.
- **Exercice 2.** Le choix doit correspondre exactement à l’un des trois noms fournis. Le refus laisse le mana intact.
- **Exercice 3.** La case est aléatoire lors d’une partie ordinaire. Le vérificateur fournit la case en argument pour contrôler les indices et la fin de partie. Le dernier essai incorrect reçoit aussi un indice.
- **Exercice 4.** La position est affichée après chaque commande. Avec cinq commandes depuis la case `0`, le vérificateur peut tester la borne gauche. La borne droite reste fixée à la case `9`.
- **Exercice 5.** Sans argument, le programme utilise la vague fournie. Des arguments optionnels permettent de contrôler aussi un arrêt anticipé, une vague sans coup fatal ou une vague vide.
- **Exercice 6.** Le classement conserve les ex æquo et précède l’ajout de la nouvelle partie. L’historique affiché garde l’ordre des parties.
- **Exercice 7.** Utiliser un objet retire sa première occurrence. Le dernier essai peut porter sur un objet présent ou absent selon les arguments fournis.
- **Exercice 8.** Les clés du dictionnaire suivent l’ordre de première apparition. L’option `--objets` seule permet d’essayer une liste vide.
- **Exercice 9.** Les dégâts des deux coups sont fournis sur l’entrée standard. Les PV sont bornés à zéro et la fiche affiche l’état après les deux coups.
- **Exercice 10.** Les personnages vivants sont affichés dans l’ordre de l’équipe, puis leurs PV sont additionnés. Une équipe entièrement KO donne un total de zéro.
- **Exercice 11.** La fonction renvoie les PV et le programme affiche les résultats des trois appels d’exemple. Le vérificateur appelle aussi la fonction directement.
- **Exercice 12.** Le programme reprend le couloir de l’exercice 4. Les essais directs couvrent aussi la borne droite et un couloir d’une seule case.
- **Exercice 13.** Les ouvertures ordinaires sont aléatoires. Le vérificateur impose les tirages pour contrôler le comptage, y compris les objets obtenus zéro fois.
- **Exercice 14.** Lina attaque en premier à chaque tour. Un KO empêche la réplique. Si les deux combattants survivent à quatre tours, le duel est nul.
- **Exercice 15.** Un contact exige l’égalité des deux coordonnées. Tous les objets de la case sont ramassés dans l’ordre de la liste.
- **Exercice 16.** Le fichier résultat tient lieu d’affichage pour le contrôle. Seuls le nombre de murs et les coordonnées sont demandés dans ce fichier. La carte est rectangulaire, sa largeur peut varier entre les essais et elle contient un seul joueur. Les coordonnées commencent à zéro, dans l’ordre colonne puis ligne. Le programme utilise des fichiers situés à côté du script, ce qui permet aussi de le lancer depuis la racine.
- **Exercice 17.** Chaque exécution ajoute une ligne. Si plusieurs joueurs atteignent le meilleur score, le premier dans le fichier est affiché.
- **Exercice 18.** La sauvegarde remplace le fichier précédent. Le vérificateur compare les valeurs et leurs types en JSON, indépendamment de la mise en forme du fichier.
- **Comparaison.** Les fins de ligne LF et CRLF sont acceptées. Le retour à la ligne final est obligatoire et les autres caractères doivent correspondre exactement au contrat.
