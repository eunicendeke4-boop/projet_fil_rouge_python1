def saisir_notes(liste_etudiants, notes):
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

def generer_bulletin(liste_etudiants, notes):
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

calculer_moyenne_lambda = lambda p, m, a: round((p + m + a) / 3, 2)