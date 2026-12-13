# ==========================================
# PARTIE 5 : Listes - Stocker plusieurs étudiants
# ==========================================

# Liste vide qui va contenir tous les étudiants
liste_etudiants = []

# --- Fonction pour ajouter un étudiant ---
def ajouter_etudiant():
    matricule = input("Matricule : ")
    nom = input("Nom : ")
    prenom = input("Prénom : ")
    age = int(input("Âge : "))
    filiere = input("Filière : ")
    
    # On crée un dictionnaire pour l'étudiant
    etudiant = {
        "matricule": matricule,
        "nom": nom,
        "prenom": prenom,
        "age": age,
        "filiere": filiere
    }
    # On l'ajoute à la liste
    liste_etudiants.append(etudiant)
    print(f"✅ Étudiant {prenom} {nom} ajouté !")

# --- Fonction pour afficher la liste ---
def afficher_etudiants():
    print(f"\n📋 Liste des étudiants ({len(liste_etudiants)} au total) :")
    if not liste_etudiants:
        print("Aucun étudiant enregistré.")
    else:
        for i, etu in enumerate(liste_etudiants):
            print(f"[{i}] {etu['matricule']} - {etu['prenom']} {etu['nom']}")

# --- Fonction pour rechercher par matricule ---
def rechercher_etudiant():
    matricule = input("Entrez le matricule à rechercher : ")
    trouve = False
    for etu in liste_etudiants:
        if etu['matricule'] == matricule:
            print(f"✅ Trouvé : {etu['prenom']} {etu['nom']}")
            trouve = True
            break
    if not trouve:
        print("❌ Étudiant non trouvé.")

# --- Trier la liste ---
def trier_etudiants():
    if liste_etudiants:
        liste_etudiants.sort(key=lambda e: e['nom'])
        print("✅ Liste triée par nom !")
    else:
        print("La liste est vide.")

# === TEST ===
print("=== AJOUT D'UN ÉTUDIANT ===")
ajouter_etudiant()
print("\n=== AJOUT D'UN 2ÈME ÉTUDIANT ===")
ajouter_etudiant()

print("\n=== AFFICHAGE DE LA LISTE ===")
afficher_etudiants()

print("\n=== RECHERCHE ===")
rechercher_etudiant()

print("\n=== TRI ===")
trier_etudiants()
afficher_etudiants()