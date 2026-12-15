# 14 — Un duel au tour par tour très court

**Durée estimée** 30 min · **Notions** fonctions, dictionnaires, boucle

## Contrat

Complète `attaquer(cible, degats)` dans `programme.py`. `cible` est un dictionnaire avec les clés `nom`, `pv` et `attaque`. Les PV et les dégâts sont des entiers non négatifs. Modifie directement `cible['pv']` en soustrayant les dégâts et en ramenant le résultat à zéro si nécessaire. La fonction n’affiche rien. Le programme utilise le dictionnaire modifié.

Lina commence avec 12 PV et une attaque de 4. Slime commence avec 9 PV et une attaque de 3. Le programme ne lit aucune ligne sur l’entrée standard. Pour une autre partie, le code de départ accepte quatre arguments dans l’ordre `pv_lina attaque_lina pv_slime attaque_slime`. Les deux combattants commencent avec au moins un PV et leurs attaques peuvent faire zéro dégât.

Joue au plus quatre tours numérotés de 1 à 4. À chaque tour, Lina attaque en premier. Si Slime a encore des PV, il réplique. Dès qu’un combattant atteint zéro PV, le duel s’arrête. Affiche le bilan après chaque tour joué, y compris si le KO a empêché la réplique. Affiche ensuite `Issue: Lina` ou `Issue: Slime` si l’un gagne. Si les deux ont encore des PV après quatre tours, affiche `Issue: nul`. Chaque ligne se termine par un retour à la ligne.

```text
Tour <numero>: Lina <pv_lina> PV, Slime <pv_slime> PV
Issue: <issue>
```

Le vérificateur importe aussi `attaquer` pour l’appeler directement. Conserve le bloc `if __name__ == "__main__"` pour que l’import ne lance pas le duel.

## Exemple d’exécution

Depuis la racine, lance `python 14_duel_tour_par_tour/programme.py`.

```text
Tour 1: Lina 9 PV, Slime 5 PV
Tour 2: Lina 6 PV, Slime 1 PV
Tour 3: Lina 6 PV, Slime 0 PV
Issue: Lina
```

Pour lancer les contrôles depuis la racine, utilise `python verifier.py 14`.
