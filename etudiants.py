def ajouter_etudiant(liste_etudiants):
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

def afficher_etudiants(liste_etudiants):
    print(f"\nListe ({len(liste_etudiants)} étudiants) :")
    for i, e in enumerate(liste_etudiants):
        moy = f" (Moy: {e['moyenne']})" if 'moyenne' in e else ""
        print(f"[{i}] {e['matricule']} - {e['prenom']} {e['nom']}{moy}")

def rechercher_etudiant(liste_etudiants):
    matricule = input("Matricule à rechercher : ")
    for e in liste_etudiants:
        if e['matricule'] == matricule:
            print(f"✅ Trouvé : {e['prenom']} {e['nom']}")
            return
    print("❌ Non trouvé.")