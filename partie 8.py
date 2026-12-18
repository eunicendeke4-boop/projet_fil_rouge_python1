# ==========================================
# PARTIE 8 : Statistiques de la classe
# ==========================================

liste_etudiants = []
notes = {}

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
    python = float(input("Python : "))
    maths = float(input("Maths : "))
    anglais = float(input("Anglais : "))
    if 0 <= python <= 20 and 0 <= maths <= 20 and 0 <= anglais <= 20:
        notes[matricule] = {"Python": python, "Mathématiques": maths, "Anglais": anglais}
        etudiant['moyenne'] = round((python + maths + anglais) / 3, 2)
        print(f"Moyenne : {etudiant['moyenne']}")
    else:
        print("Note invalide.")

def statistiques_classe():
    total = len(liste_etudiants)
    evalues = len(notes)
    admis = sum(1 for e in liste_etudiants if 'moyenne' in e and e['moyenne'] >= 10)
    ajournes = evalues - admis
    
    moyennes = [e['moyenne'] for e in liste_etudiants if 'moyenne' in e]
    
    if moyennes:
        moyenne_classe = round(sum(moyennes) / len(moyennes), 2)
        meilleure = round(max(moyennes), 2)
        plus_faible = round(min(moyennes), 2)
        excellents = [(e['prenom'], e['nom'], e['moyenne']) 
                      for e in liste_etudiants 
                      if 'moyenne' in e and e['moyenne'] >= 15]
    else:
        moyenne_classe = meilleure = plus_faible = 0
        excellents = []
    
    print("\n==================================")
    print("   STATISTIQUES DE LA CLASSE")
    print("==================================")
    print(f"Nombre d'étudiants : {total}")
    print(f"Étudiants évalués : {evalues}")
    print(f"Étudiants admis : {admis}")
    print(f"Étudiants ajournés : {ajournes}")
    print(f"Moyenne de la classe : {moyenne_classe}")
    print(f"Meilleure moyenne : {meilleure}")
    print(f"Plus faible moyenne : {plus_faible}")
    
    if excellents:
        print("Étudiants ayant une moyenne >= 15 :")
        for prenom, nom, moy in excellents:
            print(f" - {prenom} {nom} : {moy}")
    print("==================================")

# === TEST ===
# On ajoute deux étudiants pour bien voir les stats
ajouter_etudiant()
saisir_notes()
ajouter_etudiant()
saisir_notes()

statistiques_classe()