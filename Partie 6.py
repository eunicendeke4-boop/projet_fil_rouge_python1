# ==========================================
# PARTIE 6 : Notes et Moyennes
# ==========================================

# Liste globale des étudiants
liste_etudiants = []
# Dictionnaire des notes : clé = matricule, valeur = dictionnaire de notes
notes = {}

def ajouter_etudiant():
    matricule = input("Matricule : ")
    # Vérifier si le matricule existe déjà
    for e in liste_etudiants:
        if e['matricule'] == matricule:
            print("❌ Ce matricule existe déjà.")
            return
    nom = input("Nom : ")
    prenom = input("Prénom : ")
    age = int(input("Âge : "))
    filiere = input("Filière : ")
    
    etudiant = {"matricule": matricule, "nom": nom, "prenom": prenom, 
                "age": age, "filiere": filiere}
    liste_etudiants.append(etudiant)
    print(f"✅ Étudiant {prenom} {nom} enregistré !")

def saisir_notes():
    matricule = input("Matricule de l'étudiant : ")
    
    # Trouver l'étudiant dans la liste
    etudiant = None
    for e in liste_etudiants:
        if e['matricule'] == matricule:
            etudiant = e
            break
    
    if not etudiant:
        print("❌ Étudiant non trouvé.")
        return
    
    # Saisie des notes
    python = float(input("Note Python (0-20) : "))
    maths = float(input("Note Mathématiques (0-20) : "))
    anglais = float(input("Note Anglais (0-20) : "))
    
    # Validation des notes
    if 0 <= python <= 20 and 0 <= maths <= 20 and 0 <= anglais <= 20:
        notes[matricule] = {
            "Python": python,
            "Mathématiques": maths,
            "Anglais": anglais
        }
        # Calcul et stockage de la moyenne
        moyenne = (python + maths + anglais) / 3
        etudiant['moyenne'] = round(moyenne, 2)
        print(f"✅ Notes enregistrées. Moyenne : {etudiant['moyenne']}")
    else:
        print("❌ Erreur : les notes doivent être comprises entre 0 et 20.")

def afficher_etudiants():
    print(f"\n📋 Liste des étudiants ({len(liste_etudiants)} au total) :")
    for i, e in enumerate(liste_etudiants):
        moy = f" (Moy: {e['moyenne']})" if 'moyenne' in e else " (Pas de notes)"
        print(f"[{i}] {e['matricule']} - {e['prenom']} {e['nom']}{moy}")

# === TEST ===
print("=== 1. Ajouter un étudiant ===")
ajouter_etudiant()

print("\n=== 2. Enregistrer ses notes ===")
saisir_notes()

print("\n=== 3. Afficher les étudiants (avec moyenne) ===")
afficher_etudiants()