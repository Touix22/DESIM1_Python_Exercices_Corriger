import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import NamedTuple, Optional


RACINE = Path(__file__).resolve().parent
DELAI = 5


class Cas(NamedTuple):
    nom: str
    donnees: bytes
    attendu: Optional[bytes]
    arguments: tuple = ()
    code: str = ""
    fichiers_initiaux: tuple = ()
    fichiers_attendus: tuple = ()


def cas_fonction(nom, fonction, arguments, attendu):
    code = f"from programme import {fonction}\nprint(repr({fonction}(*{arguments!r})))"
    return Cas(nom, b"", f"{attendu!r}\n".encode("utf-8"), code=code)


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

CAS_EQUIPE = (
    Cas("équipe fournie", b"", b"Vivant: Lina (12 PV)\nVivant: Milo (5 PV)\nTotal PV: 17\n"),
    Cas(
        "toute l’équipe est vivante",
        b"",
        "Vivant: Zoé (4 PV)\nVivant: Yan (1 PV)\nVivant: Ana (8 PV)\nTotal PV: 13\n".encode("utf-8"),
        ("Zoé", "4", "Yan", "1", "Ana", "8"),
    ),
    Cas("toute l’équipe est KO", b"", b"Total PV: 0\n", ("Nina", "0", "Sam", "0", "Lou", "0")),
    Cas(
        "seul le dernier personnage est vivant",
        b"",
        b"Vivant: Lou (1 PV)\nTotal PV: 1\n",
        ("Nina", "0", "Sam", "0", "Lou", "1"),
    ),
)

CAS_FONCTION_DEGATS = (
    Cas("démonstration des trois appels", b"", b"PV: 8\nPV: 0\nPV: 9\n"),
    cas_fonction("dégâts non fatals", "subir_degats", (21, 6), 15),
    cas_fonction("coup fatal au PV près", "subir_degats", (7, 7), 0),
    cas_fonction("dégâts supérieurs aux PV", "subir_degats", (2, 20), 0),
    cas_fonction("zéro dégât", "subir_degats", (13, 0), 13),
    cas_fonction("personnage déjà KO", "subir_degats", (0, 3), 0),
)

CAS_FONCTION_DEPLACER = (
    Cas(
        "suite de commandes du couloir",
        b"droite\ngauche\ngauche\ndroite\ndroite\n",
        b"Position: 1\nPosition: 0\nPosition: 0\nPosition: 1\nPosition: 2\n",
    ),
    cas_fonction("déplacement vers la gauche", "deplacer", (3, "gauche", 6), 2),
    cas_fonction("déplacement vers la droite", "deplacer", (3, "droite", 6), 4),
    cas_fonction("sortie bloquée à gauche", "deplacer", (0, "gauche", 4), 0),
    cas_fonction("sortie bloquée à droite", "deplacer", (3, "droite", 4), 3),
    cas_fonction("une seule case, vers la droite", "deplacer", (0, "droite", 1), 0),
    cas_fonction("une seule case, vers la gauche", "deplacer", (0, "gauche", 1), 0),
)

TIRAGES_IMPOSES = """
import random
import sys

tirages = iter(sys.argv[1:])
sys.argv[1:] = []

def choisir(objets):
    if sorted(objets) != ['gemme', 'or', 'potion']:
        raise ValueError('random.choice doit recevoir les trois objets du contrat.')
    return next(tirages)

random.choice = choisir
"""

LANCER_COFFRE = TIRAGES_IMPOSES + """
import runpy

runpy.run_module('programme', run_name='__main__', alter_sys=True)
"""

CAS_COFFRE = (
    Cas(
        "appel direct de la fonction avec chaque objet",
        b"",
        b"'gemme'\n'or'\n'potion'\n",
        ("gemme", "or", "potion"),
        TIRAGES_IMPOSES + """
from programme import ouvrir_coffre

for _ in range(3):
    print(repr(ouvrir_coffre()))
""",
    ),
    Cas(
        "dix tirages répartis sur les trois objets",
        b"",
        b"or: 4\npotion: 4\ngemme: 2\n",
        ("potion", "gemme", "or", "potion", "or", "or", "gemme", "or", "potion", "potion"),
        LANCER_COFFRE,
    ),
    Cas(
        "dix gemmes et aucun autre objet",
        b"",
        b"or: 0\npotion: 0\ngemme: 10\n",
        ("gemme",) * 10,
        LANCER_COFFRE,
    ),
)


def cas_attaque(nom, pv, degats, attendu):
    code = (
        "from programme import attaquer\n"
        f"cible = {{'nom': 'Ogre', 'pv': {pv}, 'attaque': 7}}\n"
        f"attaquer(cible, {degats})\n"
        "print(cible['nom'], repr(cible['pv']), repr(cible['attaque']))\n"
    )
    return Cas(nom, b"", f"Ogre {attendu} 7\n".encode("utf-8"), code=code)


CAS_DUEL = (
    Cas(
        "duel fourni",
        b"",
        b"Tour 1: Lina 9 PV, Slime 5 PV\nTour 2: Lina 6 PV, Slime 1 PV\n"
        b"Tour 3: Lina 6 PV, Slime 0 PV\nIssue: Lina\n",
    ),
    Cas("Lina gagne sans réplique", b"", b"Tour 1: Lina 3 PV, Slime 0 PV\nIssue: Lina\n", ("3", "8", "4", "9")),
    Cas("Slime gagne à la réplique", b"", b"Tour 1: Lina 0 PV, Slime 7 PV\nIssue: Slime\n", ("2", "0", "7", "9")),
    Cas(
        "quatre tours sans KO",
        b"",
        b"Tour 1: Lina 19 PV, Slime 13 PV\nTour 2: Lina 18 PV, Slime 11 PV\n"
        b"Tour 3: Lina 17 PV, Slime 9 PV\nTour 4: Lina 16 PV, Slime 7 PV\nIssue: nul\n",
        ("20", "2", "15", "1"),
    ),
    Cas(
        "KO au quatrième tour",
        b"",
        b"Tour 1: Lina 7 PV, Slime 6 PV\nTour 2: Lina 5 PV, Slime 4 PV\n"
        b"Tour 3: Lina 3 PV, Slime 2 PV\nTour 4: Lina 3 PV, Slime 0 PV\nIssue: Lina\n",
        ("9", "2", "8", "2"),
    ),
    cas_attaque("attaque non fatale sur un autre monstre", 9, 2, 7),
    cas_attaque("dégâts supérieurs aux PV", 4, 9, 0),
    cas_attaque("coup sans dégât", 6, 0, 6),
)

CAS_CONTACT = (
    Cas("deux objets sur la case de départ", b"", "Ramasse: clé\nRamasse: or\n".encode("utf-8")),
    Cas("un objet aux coordonnées négatives", b"", b"Ramasse: carte\n", ("-1", "0")),
    Cas("aucun objet à l’intersection", b"", b"Aucun objet\n", ("0", "3")),
    cas_fonction("même case avec une coordonnée négative", "meme_case", ((-3, 5), (-3, 5)), True),
    cas_fonction("même x uniquement", "meme_case", ((4, 5), (4, 2)), False),
    cas_fonction("même y uniquement", "meme_case", ((1, 0), (3, 0)), False),
    cas_fonction("coordonnées inversées", "meme_case", ((1, 2), (2, 1)), False),
)

CAS_CARTE = (
    Cas(
        "carte avec des murs",
        b"",
        None,
        fichiers_initiaux=(("niveau.txt", b"#....\n...P#\n..#..\n##...\n....#\n"),),
        fichiers_attendus=(("resultat.txt", b"Murs: 6\nJoueur: 3,1\n"),),
    ),
    Cas(
        "coin supérieur gauche sans mur",
        b"",
        None,
        fichiers_initiaux=(("niveau.txt", b"P...\n....\n....\n....\n....\n"),),
        fichiers_attendus=(("resultat.txt", b"Murs: 0\nJoueur: 0,0\n"),),
    ),
    Cas(
        "coin inférieur droit",
        b"",
        None,
        fichiers_initiaux=(("niveau.txt", b"###\n###\n###\n###\n##P\n"),),
        fichiers_attendus=(("resultat.txt", b"Murs: 14\nJoueur: 2,4\n"),),
    ),
    Cas(
        "une colonne sans retour final",
        b"",
        None,
        fichiers_initiaux=(("niveau.txt", b"#\r\n.\r\n#\r\nP\r\n#"),),
        fichiers_attendus=(("resultat.txt", b"Murs: 3\nJoueur: 0,3\n"),),
    ),
)


def cas_scores_texte(nom, contenu, meilleur):
    return Cas(
        nom,
        b"",
        f"Meilleur: {meilleur}\n".encode("utf-8"),
        fichiers_initiaux=(("scores.txt", contenu.encode("utf-8")),),
        fichiers_attendus=(("scores.txt", (contenu + "Lina;350\n").encode("utf-8")),),
    )


CAS_SCORES_TEXTE = (
    cas_scores_texte("fichier fourni", "Milo;210\nSam;420\nNoé;305\n", "Sam;420"),
    cas_scores_texte("nouveau record comparé numériquement", "Théo;90\nInès;9\n", "Lina;350"),
    cas_scores_texte("égalité et score de Lina déjà présent", "Noé;350\nLina;350\nSam;0\n", "Noé;350"),
    cas_scores_texte("fichier initial vide", "", "Lina;350"),
    cas_scores_texte("record accentué et fins de ligne CRLF", "Milo;300\r\nZoé;510\r\n", "Zoé;510"),
)

PARTIE_EXEMPLE = {"nom": "Lina", "pv": 12, "niveau": 2}
PARTIE_ALTERNATIVE = {"nom": "Zoé", "pv": 0, "niveau": 7}
CAS_SAUVEGARDE = (
    Cas(
        "création de la sauvegarde et relecture",
        b"",
        b"Partie identique: oui\n",
        fichiers_attendus=(("partie.json", PARTIE_EXEMPLE),),
    ),
    Cas(
        "remplacement d’une sauvegarde précédente",
        b"",
        b"Partie identique: oui\n",
        fichiers_initiaux=(("partie.json", b'{"nom": "Milo", "pv": 1, "niveau": 9}\n'),),
        fichiers_attendus=(("partie.json", PARTIE_EXEMPLE),),
    ),
    Cas(
        "sauvegarde d’une autre partie au chemin fourni",
        b"",
        b"True\n",
        code=(
            "from pathlib import Path\nfrom programme import sauvegarder\n"
            f"partie = {PARTIE_ALTERNATIVE!r}\n"
            "originale = partie.copy()\n"
            "sauvegarder(partie, Path('autre.json'))\n"
            "print(partie == originale)\n"
        ),
        fichiers_attendus=(("autre.json", PARTIE_ALTERNATIVE),),
    ),
    Cas(
        "relecture d’un fichier JSON fourni",
        b"",
        (json.dumps(PARTIE_ALTERNATIVE, sort_keys=True) + "\n").encode("utf-8"),
        code=(
            "import json\nfrom programme import recharger\n"
            "print(json.dumps(recharger('autre.json'), sort_keys=True))\n"
        ),
        fichiers_initiaux=(("autre.json", '{"niveau": 7, "pv": 0, "nom": "Zoé"}\n'.encode("utf-8")),),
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
    "10": ("10_equipe_personnages", CAS_EQUIPE),
    "11": ("11_fonction_degats", CAS_FONCTION_DEGATS),
    "12": ("12_deplacement_reutilisable", CAS_FONCTION_DEPLACER),
    "13": ("13_coffre_aleatoire", CAS_COFFRE),
    "14": ("14_duel_tour_par_tour", CAS_DUEL),
    "15": ("15_detecter_contact", CAS_CONTACT),
    "16": ("16_carte_de_niveau", CAS_CARTE),
    "17": ("17_enregistrer_score", CAS_SCORES_TEXTE),
    "18": ("18_sauvegarde_partie", CAS_SAUVEGARDE),
}


def comparer_texte(attendu, obtenu, cible=""):
    if obtenu.replace(b"\r\n", b"\n") != attendu.replace(b"\r\n", b"\n"):
        return (
            f"Attendu{cible} : {attendu.decode('utf-8')!r}\n"
            f"Obtenu  : {obtenu.decode('utf-8', errors='backslashreplace')!r}"
        )
    return None


def verifier_fichier(dossier, nom, attendu):
    try:
        contenu = (dossier / nom).read_bytes()
    except FileNotFoundError:
        representation = attendu.decode("utf-8") if isinstance(attendu, bytes) else attendu
        return f"Attendu dans {nom} : {representation!r}\nObtenu : fichier {nom} manquant."

    if isinstance(attendu, bytes):
        return comparer_texte(attendu, contenu, f" dans {nom}")

    try:
        obtenu = json.loads(contenu.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exception:
        texte = contenu.decode("utf-8", errors="backslashreplace")
        return (
            f"Attendu dans {nom} : {attendu!r}\n"
            f"Obtenu : JSON UTF-8 invalide ({exception}). Contenu : {texte!r}"
        )

    if json.dumps(obtenu, sort_keys=True) != json.dumps(attendu, sort_keys=True):
        return f"Attendu dans {nom} : {attendu!r}\nObtenu : {obtenu!r}"
    return None


def verifier_cas(source, cas):
    """Renvoie un message d'erreur, ou None si le cas réussit."""
    with TemporaryDirectory(prefix="desim1-") as temporaire:
        dossier = Path(temporaire)
        programme = dossier / "programme.py"
        shutil.copyfile(source, programme)

        for nom, contenu in cas.fichiers_initiaux:
            (dossier / nom).write_bytes(contenu)

        commande = [sys.executable, "-E", "-X", "utf8"]
        if cas.code:
            commande.extend(["-c", cas.code])
        else:
            commande.append(str(programme))

        try:
            execution = subprocess.run(
                [*commande, *cas.arguments],
                cwd=dossier,
                input=cas.donnees,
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

        if cas.attendu is not None:
            erreur = comparer_texte(cas.attendu, execution.stdout)
            if erreur is not None:
                return erreur

        for nom, contenu in cas.fichiers_attendus:
            erreur = verifier_fichier(dossier, nom, contenu)
            if erreur is not None:
                return erreur
    return None


def verifier_exercice(exercice):
    dossier, cas_exercice = EXERCICES[exercice]
    source = RACINE / dossier / "programme.py"

    reussis = 0
    for cas in cas_exercice:
        try:
            erreur = verifier_cas(source, cas)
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
    return reussis == len(cas_exercice)


def main():
    analyseur = argparse.ArgumentParser(description="Vérifier les exercices Python DESIM1.")
    analyseur.add_argument(
        "exercice", choices=(*EXERCICES, "all"), help="numéro de l'exercice ou all pour tous les vérifier"
    )
    exercice = analyseur.parse_args().exercice

    if exercice != "all":
        return 0 if verifier_exercice(exercice) else 1

    reussis = 0
    for numero in EXERCICES:
        print(f"\n=== Exercice {numero} ===")
        if verifier_exercice(numero):
            reussis += 1

    print(f"\n{reussis}/{len(EXERCICES)} exercices réussis.")
    return 0 if reussis == len(EXERCICES) else 1


if __name__ == "__main__":
    sys.exit(main())
