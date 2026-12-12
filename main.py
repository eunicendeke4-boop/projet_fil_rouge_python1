# ==========================================
# PARTIE 1 : Saisie et validation d'un étudiant
# ==========================================

print("=== ENREGISTREMENT D'UN ÉTUDIANT ===\n")

matricule = input("Matricule : ")
nom = input("Nom : ")
prenom = input("Prénom : ")
age_str = input("Âge : ")
filiere = input("Filière : ")

# Conversion des types
age = int(age_str)

# Validation des conditions
if age < 16:
    print("Erreur : l'âge doit être supérieur ou égal à 16 ans.")
elif matricule == "ETU001":  # Remplacer par un test de doublon réel plus tard
    print("Erreur : ce matricule existe déjà.")
else:
    # Enregistrement réussi
    print(f"\nÉtudiant {prenom} {nom} enregistré avec succès !")
    
    # Résumé formaté
    print("\n--- RÉSUMÉ ---")
    print(f"Matricule : {matricule}")
    print(f"Nom       : {nom}")
    print(f"Prénom    : {prenom}")
    print(f"Âge       : {age}")
    print(f"Filière   : {filiere}")