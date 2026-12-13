# ==========================================
# PARTIE 3 : Dictionnaire pour un étudiant
# ==========================================

# Création du dictionnaire
etudiant = {
    "matricule": "ETU001",
    "nom": "DIOP",
    "prenom": "Ali",
    "age": 20,
    "filiere": "GELO"
}

# Affichage des informations
print("=== INFORMATIONS DE L'ÉTUDIANT ===")
print(f"Matricule : {etudiant['matricule']}")
print(f"Nom       : {etudiant['nom']}")
print(f"Prénom    : {etudiant['prenom']}")
print(f"Âge       : {etudiant['age']}")
print(f"Filière   : {etudiant['filiere']}")

# Modification (exemple)
etudiant['age'] = 21
print(f"\nL'âge a été mis à jour : {etudiant['age']} ans")