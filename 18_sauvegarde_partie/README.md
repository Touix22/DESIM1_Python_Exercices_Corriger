# 18 — Sauvegarder et reprendre une partie

**Durée estimée** 30 min · **Notions** fonctions, fichier JSON

## Contrat

Complète deux fonctions dans `programme.py`.

- `sauvegarder(partie, chemin)` crée ou remplace le fichier indiqué par `chemin` avec le dictionnaire `partie`, au format JSON en UTF-8. Elle ne modifie pas le dictionnaire reçu.
- `recharger(chemin)` lit le fichier JSON indiqué par `chemin` et renvoie le dictionnaire qu’il contient.

Les chemins fournis sont des objets `Path` ou des chaînes. Les dossiers existent déjà et les fichiers à recharger contiennent une partie valide. Une partie contient les clés `nom`, `pv` et `niveau`. Le nom est une chaîne non vide, les PV sont un entier non négatif et le niveau est un entier strictement positif. Les fonctions n’affichent rien. L’ordre des clés, l’indentation et le choix d’écrire les accents directement ou sous forme d’échappements JSON sont libres.

Quand tu exécutes le fichier, le programme sauvegarde `{"nom": "Lina", "pv": 12, "niveau": 2}` dans `partie.json`, à côté du script. Il recharge ensuite ce fichier et compare le dictionnaire rechargé à celui de départ. Affiche `Partie identique: oui` s’ils sont égaux ou `Partie identique: non` sinon, sur une seule ligne terminée par un retour à la ligne. Le programme ne lit aucune ligne sur l’entrée standard.

Le vérificateur contrôle le contenu JSON et appelle aussi les fonctions avec d’autres parties et chemins. Conserve le bloc `if __name__ == "__main__"` afin que l’import ne lance pas la sauvegarde.

## Indice JSON

`json.dumps` transforme une valeur Python en texte JSON et `json.loads` fait l’opération inverse. Par exemple, `json.dumps({"actif": True})` produit `{"actif": true}` et `json.loads('{"actif": true}')` renvoie `{"actif": True}`. Tu peux aussi utiliser `json.dump` et `json.load` avec un fichier ouvert.

## Exemple d’exécution

Depuis la racine, lance `python 18_sauvegarde_partie/programme.py`.

```text
Partie identique: oui
```

Voici un contenu JSON valide pour `partie.json` après l’exécution.

```json
{"nom": "Lina", "pv": 12, "niveau": 2}
```

Pour lancer les contrôles depuis la racine, utilise `python verifier.py 18`.
