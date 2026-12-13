# ==========================================
# PARTIE 4 : Tuples - Gestion des filières
# ==========================================

# Création du tuple des filières (immutables)
filières = ("GELO", "SRT", "DevWeb")

print("=== LISTE DES FILIÈRES ===")
for f in filières:
    print(f" - {f}")
print(f"Nombre de filières disponibles : {len(filières)}")

# Vérification de l'appartenance
filiere_saisie = input("\nEntrez une filière pour vérifier : ")

if filiere_saisie in filières:
    print(f"✅ La filière '{filiere_saisie}' est valide.")
else:
    print(f"❌ Erreur : La filière '{filiere_saisie}' n'existe pas dans la liste.")