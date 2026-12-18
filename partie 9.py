# ==========================================
# PARTIE 9 : Fonctions et Lambda
# ==========================================

liste_etudiants = []
notes = {}

# --- Fonctions de gestion des étudiants ---
def ajouter_etudiant():
    matricule = input("Matricule : ")
    for e in liste_etudiants:
        if e['matricule'] == matricule:
            print("Ce matricule existe déjà.")
            return
    nom = input("Nom : ")
    prenom = input("Prénom : ")
    age = int(input("Âge : "))
    filiere = input("Filière : ")
    etudiant = {"matricule": matricule, "nom": nom, "prenom": prenom, 
                "age": age, "filiere": filiere}
    liste_etudiants.append(etudiant)
    print(f"Étudiant {prenom} {nom} enregistré !")

def afficher_etudiants():
    print(f"\nListe ({len(liste_etudiants)} étudiants) :")
    for i, e in enumerate(liste_etudiants):
        moy = f" (Moy: {e['moyenne']})" if 'moyenne' in e else ""
        print(f"[{i}] {e['matricule']} - {e['prenom']} {e['nom']}{moy}")

def rechercher_etudiant():
    matricule = input("Matricule à rechercher : ")
    for e in liste_etudiants:
        if e['matricule'] == matricule:
            print(f"✅ Trouvé : {e['prenom']} {e['nom']}")
            return
    print("❌ Non trouvé.")

# --- Fonctions de gestion des notes ---
def saisir_notes():
    matricule = input("Matricule : ")
    etudiant = None
    for e in liste_etudiants:
        if e['matricule'] == matricule:
            etudiant = e
            break
    if not etudiant:
        print("Étudiant non trouvé.")
        return
    p = float(input("Python : "))
    m = float(input("Maths : "))
    a = float(input("Anglais : "))
    if 0 <= p <= 20 and 0 <= m <= 20 and 0 <= a <= 20:
        notes[matricule] = {"Python": p, "Mathématiques": m, "Anglais": a}
        etudiant['moyenne'] = round((p + m + a) / 3, 2)
        print(f"Moyenne : {etudiant['moyenne']}")
    else:
        print("Note invalide.")

def calculer_moyenne(p, m, a):
    return round((p + m + a) / 3, 2)

def generer_bulletin():
    matricule = input("Matricule : ")
    etudiant = None
    for e in liste_etudiants:
        if e['matricule'] == matricule:
            etudiant = e
            break
    if not etudiant or matricule not in notes:
        print("Données manquantes.")
        return
    
    n = notes[matricule]
    moy = etudiant['moyenne']
    dec = "ADMIS" if moy >= 10 else "AJOURNÉ"
    
    print(f"\n=== BULLETIN : {etudiant['prenom']} {etudiant['nom']} ===")
    print(f"Moyenne : {moy} -> Décision : {dec}")

def statistiques_classe():
    total = len(liste_etudiants)
    evalues = len(notes)
    admis = sum(1 for e in liste_etudiants if 'moyenne' in e and e['moyenne'] >= 10)
    ajournes = evalues - admis
    moyennes = [e['moyenne'] for e in liste_etudiants if 'moyenne' in e]
    
    if moyennes:
        mc = round(sum(moyennes)/len(moyennes), 2)
        meilleur = round(max(moyennes), 2)
        plus_faible = round(min(moyennes), 2)
    else:
        mc = meilleur = plus_faible = 0
        
    print(f"\n=== STATISTIQUES ===")
    print(f"Total: {total} | Évalués: {evalues} | Admis: {admis} | Ajournés: {ajournes}")
    print(f"Moy. Classe: {mc} | Meilleure: {meilleur} | Plus faible: {plus_faible}")

def afficher_menu():
    print("\n1. Ajouter | 2. Afficher | 3. Rechercher")
    print("4. Notes | 5. Bulletin | 6. Stats | 7. Quitter")

# --- Fonction Lambda ---
calculer_moyenne_lambda = lambda p, m, a: round((p + m + a) / 3, 2)

# === TEST ===
ajouter_etudiant()
saisir_notes()
afficher_etudiants()
rechercher_etudiant()
generer_bulletin()
statistiques_classe()

# Test de la lambda
print(f"\n=== TEST LAMBDA ===")
print(f"Calcul avec lambda (15, 12, 14) : {calculer_moyenne_lambda(15, 12, 14)}")