# 11 — Une fonction de dégâts

**Durée estimée** 20 min · **Notions** paramètres, `return`, tests

## Contrat

Complète `subir_degats(pv, degats)` dans `programme.py`. Les deux paramètres sont des entiers non négatifs. La fonction renvoie les PV restants sous forme d’entier. Elle soustrait les dégâts et borne le résultat à zéro. Un coup sans dégât laisse les PV identiques. Un coup fatal, exact ou excessif, donne zéro. Un personnage déjà à zéro PV reste à zéro. La fonction renvoie la valeur sans l’afficher.

Quand tu exécutes le fichier, le programme appelle la fonction avec les trois paires fournies, dans l’ordre `(12, 4)`, `(5, 8)`, `(9, 0)`. Il ne lit aucune ligne sur l’entrée standard. Pour chaque appel, affiche exactement une ligne `PV: <resultat>`, terminée par un retour à la ligne. Le vérificateur importe aussi le fichier pour appeler la fonction avec d’autres valeurs. L’import ne doit déclencher ni saisie ni affichage. Conserve le bloc `if __name__ == "__main__"` fourni.

## Exemple d’exécution

Depuis la racine, lance `python 11_fonction_degats/programme.py`.

```text
PV: 8
PV: 0
PV: 9
```

Pour lancer les contrôles depuis la racine, utilise `python verifier.py 11`.
