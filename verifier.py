import argparse
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import NamedTuple


RACINE = Path(__file__).resolve().parent
DELAI = 5


class Cas(NamedTuple):
    nom: str
    donnees: bytes
    attendu: bytes
    arguments: tuple = ()


CAS_HEROS = (
    Cas("coup normal", b"19\n6\n", b"PV: 13\nEtat: vivant\n"),
    Cas("zéro dégât", b"7\n0\n", b"PV: 7\nEtat: vivant\n"),
    Cas("coup fatal au PV près", b"9\n9\n", b"PV: 0\nEtat: KO\n"),
    Cas("dégâts supérieurs aux PV", b"4\n11\n", b"PV: 0\nEtat: KO\n"),
    Cas("héros déjà KO", b"0\n0\n", b"PV: 0\nEtat: KO\n"),
)

CAS_SORT = (
    Cas("étincelle lancée", b"10\netincelle\n", b"Sort: lance\nMana: 7\n"),
    Cas("coût exact du sort de glace", b"5\nglace\n", b"Sort: lance\nMana: 0\n"),
    Cas("tempête lancée", b"9\ntempete\n", b"Sort: lance\nMana: 1\n"),
    Cas("un point de mana manque", b"7\ntempete\n", b"Sort: mana insuffisant\nMana: 7\n"),
    Cas("réserve vide", b"0\netincelle\n", b"Sort: mana insuffisant\nMana: 0\n"),
    Cas("sort inconnu", b"20\nfoudre\n", b"Sort: inconnu\nMana: 20\n"),
    Cas("choix vide", b"8\n\n", b"Sort: inconnu\nMana: 8\n"),
    Cas("choix avec un espace", b"11\nglace \n", b"Sort: inconnu\nMana: 11\n"),
)

CAS_TRESOR = (
    Cas("victoire au premier essai, case 1", b"1\n", b"victoire\n", ("1",)),
    Cas("indices dans les deux sens", b"4\n18\n11\n", b"plus haut\nplus bas\nvictoire\n", ("11",)),
    Cas(
        "victoire au sixième essai, case 20",
        b"10\n15\n15\n18\n19\n20\n",
        b"plus haut\nplus haut\nplus haut\nplus haut\nplus haut\nvictoire\n",
        ("20",),
    ),
    Cas(
        "six essais incorrects avec une proposition répétée",
        b"9\n2\n8\n6\n6\n9\n",
        b"plus bas\nplus haut\nplus bas\nplus haut\nplus haut\nplus bas\ndefaite\n",
        ("7",),
    ),
)

CAS_COULOIR = (
    Cas(
        "cinq commandes vers la gauche",
        b"gauche\ngauche\ngauche\ngauche\ngauche\n",
        b"Position: 0\nPosition: 0\nPosition: 0\nPosition: 0\nPosition: 0\n",
    ),
    Cas(
        "cinq commandes vers la droite",
        b"droite\ndroite\ndroite\ndroite\ndroite\n",
        b"Position: 1\nPosition: 2\nPosition: 3\nPosition: 4\nPosition: 5\n",
    ),
    Cas(
        "retour à zéro puis nouveau déplacement",
        b"droite\ngauche\ngauche\ndroite\ndroite\n",
        b"Position: 1\nPosition: 0\nPosition: 0\nPosition: 1\nPosition: 2\n",
    ),
)

CAS_VAGUE = (
    Cas("vague fournie", b"", b"PV: 0\nAttaques: 4\n"),
    Cas("coup fatal dès la première attaque", b"", b"PV: 0\nAttaques: 1\n", ("3", "6", "2", "1")),
    Cas("coup fatal au PV près", b"", b"PV: 0\nAttaques: 2\n", ("8", "3", "5", "9")),
    Cas("survie et attaque sans dégât", b"", b"PV: 5\nAttaques: 3\n", ("9", "2", "0", "2")),
    Cas("vague vide", b"", b"PV: 12\nAttaques: 0\n", ("12",)),
    Cas("héros déjà KO", b"", b"PV: 0\nAttaques: 0\n", ("0", "0", "5")),
)

CAS_SCORES = (
    Cas(
        "historique fourni et nouveau record",
        b"700\n",
        b"Dernier: 90\nMeilleur: 450\nTop: [450, 450, 300]\nScores: [120, 450, 300, 450, 90, 700]\n",
    ),
    Cas(
        "dernier score déjà en tête du classement",
        b"1\n",
        b"Dernier: 79\nMeilleur: 79\nTop: [79, 70, 40]\nScores: [40, 0, 70, 21, 79, 1]\n",
        ("40", "0", "70", "21", "79"),
    ),
    Cas(
        "une seule partie à zéro",
        b"14\n",
        b"Dernier: 0\nMeilleur: 0\nTop: [0]\nScores: [0, 14]\n",
        ("0",),
    ),
    Cas(
        "deux scores identiques",
        b"0\n",
        b"Dernier: 12\nMeilleur: 12\nTop: [12, 12]\nScores: [12, 12, 0]\n",
        ("12", "12"),
    ),
)

CAS_SAC = (
    Cas(
        "sac fourni et objet absent",
        b"",
        (
            "Apres ramassage: ['clé', 'potion', 'potion', 'potion']\n"
            "Apres utilisation: ['clé', 'potion', 'potion']\n"
            "Apres essai: ['clé', 'potion', 'potion']\n"
        ).encode("utf-8"),
    ),
    Cas(
        "première occurrence des objets en double",
        b"",
        (
            "Apres ramassage: ['potion', 'clé', 'potion', 'or', 'clé', 'potion']\n"
            "Apres utilisation: ['clé', 'potion', 'or', 'clé', 'potion']\n"
            "Apres essai: ['potion', 'or', 'clé', 'potion']\n"
        ).encode("utf-8"),
        ("clé", "potion", "clé", "potion", "or", "clé"),
    ),
    Cas(
        "sac initial vide",
        b"",
        b"Apres ramassage: ['potion']\nApres utilisation: []\nApres essai: []\n",
        ("potion",),
    ),
    Cas(
        "le dernier objet est utilisé",
        b"",
        b"Apres ramassage: ['or', 'potion']\nApres utilisation: ['or']\nApres essai: []\n",
        ("or", "or"),
    ),
)

CAS_QUANTITES = (
    Cas("liste fournie", b"", b"{'bois': 3, 'pierre': 1, 'or': 1}\n"),
    Cas(
        "ordre de première apparition",
        b"",
        b"{'zinc': 1, 'or': 1, 'bois': 1}\n",
        ("--objets", "zinc", "or", "bois"),
    ),
    Cas(
        "plusieurs objets en double",
        b"",
        "{'clé': 2, 'pierre': 3}\n".encode("utf-8"),
        ("--objets", "clé", "pierre", "clé", "pierre", "pierre"),
    ),
    Cas("copies du même objet", b"", b"{'or': 4}\n", ("--objets", "or", "or", "or", "or")),
    Cas("liste vide", b"", b"{}\n", ("--objets",)),
)

CAS_MONSTRE = (
    Cas("deux coups non fatals", b"3\n1\n", b"Nom: Slime\nPV: 6\nAttaque: 3\nEtat: vivant\n"),
    Cas("deux coups sans dégât", b"0\n0\n", b"Nom: Slime\nPV: 10\nAttaque: 3\nEtat: vivant\n"),
    Cas("coup fatal au PV près", b"6\n4\n", b"Nom: Slime\nPV: 0\nAttaque: 3\nEtat: KO\n"),
    Cas("second coup supérieur aux PV restants", b"5\n20\n", b"Nom: Slime\nPV: 0\nAttaque: 3\nEtat: KO\n"),
    Cas("premier coup fatal", b"14\n2\n", b"Nom: Slime\nPV: 0\nAttaque: 3\nEtat: KO\n"),
)

CAS_CARTE = (
    Cas(
        "carte avec des murs",
        b"#....\n...P#\n..#..\n##...\n....#\n",
        b"Murs: 6\nJoueur: 3,1\n",
    ),
    Cas(
        "coin supérieur gauche sans mur",
        b"P...\n....\n....\n....\n....\n",
        b"Murs: 0\nJoueur: 0,0\n",
    ),
    Cas(
        "coin inférieur droit",
        b"###\n###\n###\n###\n##P\n",
        b"Murs: 14\nJoueur: 2,4\n",
    ),
    Cas(
        "une colonne sans retour final",
        b"#\r\n.\r\n#\r\nP\r\n#",
        b"Murs: 3\nJoueur: 0,3\n",
    ),
)

EXERCICES = {
    "1": ("01_heros_en_vie", CAS_HEROS),
    "2": ("02_sort_et_mana", CAS_SORT),
    "3": ("03_nombre_mystere", CAS_TRESOR),
    "4": ("04_deplacement_couloir", CAS_COULOIR),
    "5": ("05_vague_ennemis", CAS_VAGUE),
    "6": ("06_scores_arcade", CAS_SCORES),
    "7": ("07_sac_a_dos", CAS_SAC),
    "8": ("08_quantites_objets", CAS_QUANTITES),
    "9": ("09_fiche_monstre", CAS_MONSTRE),
    "16": ("16_carte_de_niveau", CAS_CARTE),
}


def verifier_cas(source, cas, avec_fichier):
    """Renvoie un message d'erreur, ou None si le cas réussit."""
    with TemporaryDirectory(prefix="desim1-") as temporaire:
        dossier = Path(temporaire)
        programme = dossier / "programme.py"
        shutil.copyfile(source, programme)

        donnees = cas.donnees
        if avec_fichier:
            (dossier / "niveau.txt").write_bytes(donnees)
            donnees = b""

        try:
            execution = subprocess.run(
                [sys.executable, "-E", "-X", "utf8", str(programme), *cas.arguments],
                cwd=dossier,
                input=donnees,
                capture_output=True,
                timeout=DELAI,
            )
        except subprocess.TimeoutExpired:
            return f"Le programme ne s'est pas terminé en {DELAI} secondes."

        if execution.returncode != 0:
            diagnostic = execution.stderr.decode("utf-8", errors="replace").rstrip()
            message = f"Erreur d'exécution (code {execution.returncode})."
            if diagnostic:
                message += f"\n{diagnostic}"
            return message

        obtenu = execution.stdout
        if avec_fichier:
            try:
                obtenu = (dossier / "resultat.txt").read_bytes()
            except FileNotFoundError:
                return (
                    f"Attendu dans resultat.txt : {cas.attendu.decode('utf-8')!r}\n"
                    "Obtenu : fichier resultat.txt manquant."
                )

        if obtenu.replace(b"\r\n", b"\n") != cas.attendu:
            return (
                f"Attendu : {cas.attendu.decode('utf-8')!r}\n"
                f"Obtenu  : {obtenu.decode('utf-8', errors='backslashreplace')!r}"
            )
    return None


def main():
    analyseur = argparse.ArgumentParser(description="Vérifier un exercice Python DESIM1.")
    analyseur.add_argument("exercice", choices=EXERCICES, help="numéro de l'exercice")
    exercice = analyseur.parse_args().exercice

    avec_fichier = exercice == "16"
    dossier, cas_exercice = EXERCICES[exercice]
    source = RACINE / dossier / "programme.py"

    reussis = 0
    for cas in cas_exercice:
        try:
            erreur = verifier_cas(source, cas, avec_fichier)
        except OSError as exception:
            erreur = f"Erreur de fichier ou de lancement. {exception}"

        if erreur is None:
            print(f"[OK] {cas.nom}")
            reussis += 1
        else:
            print(f"[ÉCHEC] {cas.nom}")
            for ligne in erreur.splitlines():
                print(f"  {ligne}")

    print(f"\n{reussis}/{len(cas_exercice)} cas réussis.")
    return 0 if reussis == len(cas_exercice) else 1


if __name__ == "__main__":
    sys.exit(main())
