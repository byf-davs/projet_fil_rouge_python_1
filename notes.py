"""Notes, moyennes et bulletin de notes."""

from etudiants import rechercher_etudiant

MATIERES = ("Python", "Mathématiques", "Anglais")
SEUIL_ADMISSION = 10

# Fonction lambda : moyenne de trois notes
moyenne_trois_notes = lambda a, b, c: (a + b + c) / 3


def saisir_note(matiere):
    """Demande une note jusqu'à ce qu'elle soit comprise entre 0 et 20."""
    while True:
        saisie = input(f"Note de {matiere} : ").strip().replace(",", ".")
        if saisie.replace(".", "", 1).isdecimal() and float(saisie) <= 20:
            return float(saisie)
        print("Erreur : la note doit être comprise entre 0 et 20.")


def calculer_moyenne(notes):
    """Calcule la moyenne des notes d'un dictionnaire {matière: note}."""
    return moyenne_trois_notes(notes["Python"], notes["Mathématiques"], notes["Anglais"])


def saisir_notes():
    """Enregistre les trois notes d'un étudiant et calcule sa moyenne."""
    matricule = input("Matricule : ").strip().upper()
    etudiant = rechercher_etudiant(matricule)
    if etudiant is None:
        print("Étudiant introuvable.")
        return
    notes = {}
    for matiere in MATIERES:
        notes[matiere] = saisir_note(matiere)
    etudiant["notes"] = notes
    etudiant["moyenne"] = calculer_moyenne(notes)
    print(f"Notes enregistrées. Moyenne : {etudiant['moyenne']:.2f}")


def decision(moyenne):
    """Retourne ADMIS ou AJOURNÉ selon la moyenne."""
    if moyenne >= SEUIL_ADMISSION:
        return "ADMIS"
    return "AJOURNÉ"


def generer_bulletin():
    """Affiche le bulletin d'un étudiant à partir de son matricule."""
    matricule = input("Matricule : ").strip().upper()
    etudiant = rechercher_etudiant(matricule)
    if etudiant is None:
        print("Étudiant introuvable.")
    elif "notes" not in etudiant:
        print("Cet étudiant n'a pas encore de notes.")
    else:
        print("=" * 34)
        print("        BULLETIN DE NOTES")
        print("=" * 34)
        print()
        print(f"Matricule : {etudiant['matricule']}")
        print(f"Nom       : {etudiant['nom']}")
        print(f"Prénom    : {etudiant['prenom']}")
        print()
        print(f"{'Matières':<25}{'Notes':>9}")
        print("-" * 34)
        for matiere, note in etudiant["notes"].items():
            print(f"{matiere:<25}{note:>9.2f}")
        print("-" * 34)
        print(f"{'Moyenne générale':<25}{etudiant['moyenne']:>9.2f}")
        print()
        print("Décision :", decision(etudiant["moyenne"]))
        print("=" * 34)



def tester_lambda():
    """Teste la fonction lambda avec des données d'exemple."""
    assert round(moyenne_trois_notes(15, 12, 16), 2) == 14.33
    assert moyenne_trois_notes(10, 10, 10) == 10
    assert moyenne_trois_notes(0, 0, 0) == 0
    print("Test de la lambda moyenne_trois_notes : OK (15, 12, 16 ->",
          f"{moyenne_trois_notes(15, 12, 16):.2f})")
