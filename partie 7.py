# ==========================================
# PARTIE 7 : Bulletin de notes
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

def generer_bulletin():
    matricule = input("Matricule de l'étudiant : ")
    etudiant = None
    for e in liste_etudiants:
        if e['matricule'] == matricule:
            etudiant = e
            break
    
    if not etudiant:
        print("Étudiant non trouvé.")
        return
    if matricule not in notes:
        print("Aucune note enregistrée pour cet étudiant.")
        return
    
    n = notes[matricule]
    moyenne = etudiant['moyenne']
    decision = "ADMIS" if moyenne >= 10 else "AJOURNÉ"
    
    print("\n==================================")
    print("   BULLETIN DE NOTES")
    print("==================================")
    print(f"Matricule : {etudiant['matricule']}")
    print(f"Nom : {etudiant['nom']}")
    print(f"Prénom : {etudiant['prenom']}")
    print("Matières", "Notes")
    print("-" * 45)
    print(f"Python          {n['Python']}")
    print(f"Mathématiques   {n['Mathématiques']}")
    print(f"Anglais         {n['Anglais']}")
    print("-" * 50)
    print(f"Moyenne générale {moyenne}")
    print(f"Décision : {decision}")
    print("==================================")

# === TEST ===
ajouter_etudiant()
saisir_notes()
generer_bulletin()