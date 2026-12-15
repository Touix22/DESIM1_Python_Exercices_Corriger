import argparse
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


RACINE = Path(__file__).resolve().parent
DELAI = 5

CAS_HEROS = (
    ("coup normal", b"19\n6\n", b"PV: 13\nEtat: vivant\n"),
    ("zéro dégât", b"7\n0\n", b"PV: 7\nEtat: vivant\n"),
    ("coup fatal au PV près", b"9\n9\n", b"PV: 0\nEtat: KO\n"),
    ("dégâts supérieurs aux PV", b"4\n11\n", b"PV: 0\nEtat: KO\n"),
    ("héros déjà KO", b"0\n0\n", b"PV: 0\nEtat: KO\n"),
)

CAS_CARTE = (
    (
        "carte avec des murs",
        b"#....\n...P#\n..#..\n##...\n....#\n",
        b"Murs: 6\nJoueur: 3,1\n",
    ),
    (
        "coin supérieur gauche sans mur",
        b"P...\n....\n....\n....\n....\n",
        b"Murs: 0\nJoueur: 0,0\n",
    ),
    (
        "coin inférieur droit",
        b"###\n###\n###\n###\n##P\n",
        b"Murs: 14\nJoueur: 2,4\n",
    ),
    (
        "une colonne sans retour final",
        b"#\r\n.\r\n#\r\nP\r\n#",
        b"Murs: 3\nJoueur: 0,3\n",
    ),
)


def verifier_cas(source, donnees, attendu, avec_fichier):
    """Renvoie un message d'erreur, ou None si le cas réussit."""
    with TemporaryDirectory(prefix="desim1-") as temporaire:
        dossier = Path(temporaire)
        programme = dossier / "programme.py"
        shutil.copyfile(source, programme)

        if avec_fichier:
            (dossier / "niveau.txt").write_bytes(donnees)
            donnees = b""

        try:
            execution = subprocess.run(
                [sys.executable, "-X", "utf8", str(programme)],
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
                    f"Attendu dans resultat.txt : {attendu.decode('utf-8')!r}\n"
                    "Obtenu : fichier resultat.txt manquant."
                )

        if obtenu.replace(b"\r\n", b"\n") != attendu:
            return (
                f"Attendu : {attendu.decode('utf-8')!r}\n"
                f"Obtenu  : {obtenu.decode('utf-8', errors='backslashreplace')!r}"
            )
    return None


def main():
    analyseur = argparse.ArgumentParser(description="Vérifier un exercice Python DESIM1.")
    analyseur.add_argument("exercice", choices=("1", "16"), help="numéro de l'exercice")
    exercice = analyseur.parse_args().exercice

    avec_fichier = exercice == "16"
    if avec_fichier:
        source = RACINE / "16_carte_de_niveau" / "programme.py"
        cas = CAS_CARTE
    else:
        source = RACINE / "01_heros_en_vie" / "programme.py"
        cas = CAS_HEROS

    reussis = 0
    for nom, donnees, attendu in cas:
        try:
            erreur = verifier_cas(source, donnees, attendu, avec_fichier)
        except OSError as exception:
            erreur = f"Erreur de fichier ou de lancement. {exception}"

        if erreur is None:
            print(f"[OK] {nom}")
            reussis += 1
        else:
            print(f"[ÉCHEC] {nom}")
            for ligne in erreur.splitlines():
                print(f"  {ligne}")

    print(f"\n{reussis}/{len(cas)} cas réussis.")
    return 0 if reussis == len(cas) else 1


if __name__ == "__main__":
    sys.exit(main())
