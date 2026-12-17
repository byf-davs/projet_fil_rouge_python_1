"""Publie le projet sur GitHub, une tâche = un commit.

Usage :
    python publier.py URL_DU_DEPOT [numero_de_la_premiere_tache]

Exemples :
    python publier.py https://github.com/PSEUDO/projet_fil_rouge_python1.git        (dépôt vide : tout depuis la tâche 02)
    python publier.py https://github.com/PSEUDO/projet_fil_rouge_python1.git 06     (reprend à la tâche 06)
"""
import os
import shutil
import subprocess
import sys

ETAPES = [('02', 'Tâche 2 : création de main.py'), ('03', "Tâche 3 : saisie et validation d'un étudiant"), ('04', 'Tâche 4 : résumé formaté'), ('05', 'Tâche 5 : menu interactif'), ('06', 'Tâche 6 : dictionnaire étudiant'), ('07', 'Tâche 7 : tuple des filières'), ('08', 'Tâche 8 : affichage des filières'), ('09', 'Tâche 9 : vérification de la filière'), ('10', 'Tâche 10 : liste des étudiants'), ('11', 'Tâche 11 : ajout multiple, recherche et tri'), ('12', 'Tâche 12 : notes et moyennes'), ('13', 'Tâche 13 : bulletin de notes'), ('14', 'Tâche 14 : statistiques de la classe'), ('15', 'Tâche 15 : refactorisation en fonctions'), ('16', 'Tâche 16 : fonction lambda moyenne de trois notes'), ('17', 'Tâche 17 : répartition du code en modules')]


def git(*args):
    subprocess.run(["git", "-C", "depot", *args], check=True)


if len(sys.argv) not in (2, 3):
    sys.exit(__doc__)
if os.path.exists("depot"):
    sys.exit("Le dossier depot existe déjà : supprime-le ou renomme-le avant de relancer.")
depart = sys.argv[2] if len(sys.argv) == 3 else "02"
if depart not in [n for n, _ in ETAPES]:
    sys.exit("Numéro de tâche inconnu : " + depart)

subprocess.run(["git", "clone", sys.argv[1], "depot"], check=True)
dossier = "depot/gestion_etudiants"
os.makedirs(dossier, exist_ok=True)

for numero, message in ETAPES:
    if numero < depart:
        continue
    for nom in os.listdir(f"etapes/{numero}"):
        if not nom.endswith(".py"):
            continue
        shutil.copy(f"etapes/{numero}/{nom}", f"{dossier}/{nom}")
    git("add", "gestion_etudiants")
    if subprocess.run(["git", "-C", "depot", "diff", "--cached", "--quiet"]).returncode == 0:
        print("Rien à valider pour la tâche", numero)
        continue
    git("commit", "-m", message)
    print("Commit :", message)

git("push", "-u", "origin", "HEAD")
print("Terminé : vérifie les commits sur GitHub.")
