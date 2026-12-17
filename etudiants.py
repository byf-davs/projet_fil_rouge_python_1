"""Gestion des étudiants : saisie, ajout, recherche et affichage."""

FILIERES = ("GELO", "SRT", "DevWeb")
CRITERES = ("matricule", "nom", "prenom", "age", "filiere")

etudiants = []   # liste des dictionnaires étudiants (partagée avec les autres modules)


def afficher_filieres():
    """Affiche les filières existantes et leur nombre."""
    print("Filières :", ", ".join(FILIERES))
    print("Nombre de filières :", len(FILIERES))


def afficher_une_ligne(etudiant):
    """Affiche les informations d'un étudiant sur une ligne."""
    print(f"{etudiant['matricule']} | {etudiant['prenom']} {etudiant['nom']} | "
          f"{etudiant['age']} ans | {etudiant['filiere']}")


def rechercher_etudiant(matricule):
    """Retourne le dictionnaire de l'étudiant, ou None s'il n'existe pas."""
    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            return etudiant
    return None


def ajouter_etudiant():
    """Saisit et enregistre un étudiant. Retourne True si l'ajout a réussi."""
    matricule = input("Matricule : ").strip().upper()
    nom = input("Nom : ").strip().upper()
    prenom = input("Prénom : ").strip().title()
    saisie_age = input("Âge : ").strip()
    filiere = input("Filière : ").strip()

    if matricule == "" or nom == "" or prenom == "":
        print("Erreur : matricule, nom et prénom sont obligatoires.")
    elif rechercher_etudiant(matricule) is not None:
        print("Erreur : ce matricule existe déjà.")
    elif not saisie_age.isdecimal():
        print("Erreur : l'âge doit être un nombre entier.")
    elif int(saisie_age) < 16:
        print("Erreur : l'âge doit être supérieur ou égal à 16 ans.")
    elif filiere not in FILIERES:
        print("Erreur : filière inconnue. Choix possibles :", ", ".join(FILIERES))
    else:
        etudiant = {
            "matricule": matricule,
            "nom": nom,
            "prenom": prenom,
            "age": int(saisie_age),
            "filiere": filiere
        }
        etudiants.append(etudiant)
        print("Étudiant enregistré avec succès.")
        afficher_une_ligne(etudiant)
        return True
    return False


def ajouter_plusieurs_etudiants():
    """Ajoute des étudiants tant que l'utilisateur répond 'o'."""
    continuer = "o"
    while continuer == "o":
        ajouter_etudiant()
        continuer = input("Ajouter un autre étudiant ? (o/n) : ").strip().lower()


def afficher_etudiants():
    """Sous-menu d'affichage : liste, indice, appartenance, tri."""
    print("a. Liste complète")
    print("b. Afficher par indice")
    print("c. Vérifier l'appartenance")
    print("d. Trier les étudiants")
    option = input("Option : ").strip().lower()
    print("Nombre total d'étudiants :", len(etudiants))

    if option == "a":
        for etudiant in etudiants:
            afficher_une_ligne(etudiant)
    elif option == "b":
        saisie = input("Indice (à partir de 0) : ").strip()
        if saisie.isdecimal() and int(saisie) < len(etudiants):
            afficher_une_ligne(etudiants[int(saisie)])
        else:
            print("Indice invalide.")
    elif option == "c":
        matricule = input("Matricule : ").strip().upper()
        if rechercher_etudiant(matricule) is not None:
            print("Cet étudiant appartient à la liste.")
        else:
            print("Cet étudiant n'appartient pas à la liste.")
    elif option == "d":
        critere = input("Critère (" + ", ".join(CRITERES) + ") : ").strip().lower()
        if critere in CRITERES:
            etudiants.sort(key=lambda e: e[critere])
            for etudiant in etudiants:
                afficher_une_ligne(etudiant)
        else:
            print("Critère invalide.")
    else:
        print("Option invalide.")
