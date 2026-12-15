# 05 — La vague d’ennemis

**Durée estimée** 20 min · **Notions** parcours, accumulateur, `break`

## Contrat

Complète `programme.py`. Sans argument, le héros commence avec `15` PV et reçoit les attaques `[3, 5, 2, 8]`. Le programme ne lit aucune ligne sur l’entrée standard. Pour essayer une autre vague, le code de départ accepte les PV initiaux suivis des dégâts de chaque ennemi comme arguments de la commande. Les valeurs sont des entiers non négatifs et la liste des dégâts peut être vide. Le vérificateur utilise aussi cette option. Conserve ce mécanisme dans ton programme.

Traite les attaques dans l’ordre. Pour chaque attaque reçue, soustrais ses dégâts sans descendre sous zéro et augmente le nombre d’attaques subies de un. Une attaque sans dégâts compte. Le coup fatal compte également, puis le héros ne reçoit plus aucune attaque. Si le héros commence à zéro PV ou si la vague est vide, il ne subit aucune attaque.

Affiche exactement deux lignes, chacune terminée par un retour à la ligne, avec les PV finaux et le nombre d’attaques subies.

```text
PV: <pv_restants>
Attaques: <nombre>
```

## Exemple d’exécution

Depuis la racine, lance `python 05_vague_ennemis/programme.py`.

Sortie attendue

```text
PV: 0
Attaques: 4
```

Avec `python 05_vague_ennemis/programme.py 6 2 4 9`, le héros tombe à zéro dès la deuxième attaque.

```text
PV: 0
Attaques: 2
```

Pour lancer les contrôles depuis la racine, utilise `python verifier.py 5`.
