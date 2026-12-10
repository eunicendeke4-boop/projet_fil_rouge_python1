def statistiques_classe(liste_etudiants, notes):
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
    print("\n========================================")
    print("   GESTION DES ETUDIANTS")
    print("========================================")
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")
    print("========================================")