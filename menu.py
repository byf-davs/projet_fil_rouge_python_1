"""Menu principal et boucle d'exécution."""

from etudiants import (afficher_filieres, ajouter_plusieurs_etudiants,
                       afficher_etudiants, rechercher_etudiant, afficher_une_ligne)
from notes import saisir_notes, generer_bulletin, tester_lambda
from statistiques import statistiques_classe


def afficher_menu():
    """Affiche le menu principal."""
    print("=" * 40)
    print("        GESTION DES ETUDIANTS")
    print("=" * 40)
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")
    print("=" * 40)



def lancer():
    """Boucle principale : le programme reste actif jusqu'à Quitter."""
    tester_lambda()
    afficher_filieres()
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "1":
            ajouter_plusieurs_etudiants()
        elif choix == "2":
            afficher_etudiants()
        elif choix == "3":
            matricule = input("Matricule recherché : ").strip().upper()
            etudiant = rechercher_etudiant(matricule)
            if etudiant is None:
                print("Étudiant introuvable.")
            else:
                afficher_une_ligne(etudiant)
        elif choix == "4":
            saisir_notes()
        elif choix == "5":
            generer_bulletin()
        elif choix == "6":
            statistiques_classe()
        elif choix == "7":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")

