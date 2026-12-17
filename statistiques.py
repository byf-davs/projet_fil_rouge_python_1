"""Statistiques de la classe."""

from etudiants import etudiants
from notes import decision


def statistiques_classe():
    """Affiche les statistiques de la classe."""
    evalues = []
    for etudiant in etudiants:
        if "moyenne" in etudiant:
            evalues.append(etudiant)

    admis = 0
    for etudiant in evalues:
        if decision(etudiant["moyenne"]) == "ADMIS":
            admis += 1

    print("=" * 34)
    print("     STATISTIQUES DE LA CLASSE")
    print("=" * 34)
    print()
    print(f"Nombre d'étudiants : {len(etudiants)}")
    print(f"Étudiants évalués : {len(evalues)}")
    print(f"Étudiants admis : {admis}")
    print(f"Étudiants ajournés : {len(evalues) - admis}")

    if len(evalues) > 0:
        moyennes = []
        for etudiant in evalues:
            moyennes.append(etudiant["moyenne"])
        print()
        print(f"Moyenne de la classe : {sum(moyennes) / len(moyennes):.2f}")
        print(f"Meilleure moyenne : {max(moyennes):.2f}")
        print(f"Plus faible moyenne : {min(moyennes):.2f}")
        print()
        print("Étudiants ayant une moyenne >= 15 :")
        for etudiant in evalues:
            if etudiant["moyenne"] >= 15:
                print(f"- {etudiant['prenom']} {etudiant['nom']} : {etudiant['moyenne']:.2f}")
    else:
        print()
        print("Aucune note enregistrée pour le moment.")
    print()
    print("=" * 34)
