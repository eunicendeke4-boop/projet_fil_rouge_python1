from menu import afficher_menu
from etudiants import ajouter_etudiant, afficher_etudiants, rechercher_etudiant
from notes import saisir_notes, generer_bulletin, calculer_moyenne_lambda
from statistiques import statistiques_classe

liste_etudiants = []
notes = {}

while True:
    afficher_menu()
    choix = input("Votre choix : ")
    
    if choix == "1":
        ajouter_etudiant(liste_etudiants)
    elif choix == "2":
        afficher_etudiants(liste_etudiants)
    elif choix == "3":
        rechercher_etudiant(liste_etudiants)
    elif choix == "4":
        saisir_notes(liste_etudiants, notes)
    elif choix == "5":
        generer_bulletin(liste_etudiants, notes)
    elif choix == "6":
        statistiques_classe(liste_etudiants, notes)
    elif choix == "7":
        print("Au revoir !")
        break
    else:
        print("Choix invalide.")