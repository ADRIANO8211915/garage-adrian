# GARAGE D'ADRIAN - VERSION FINALE

stock = ["Huile moteur", "Filtre à huile", "Bougies"]
total_journee = 0

print("=== GARAGE D'ADRIAN - OUVERT ===")

while True:
    print("\n--- MENU ---")
    print("1. Faire une vidange")
    print("2. Voir le stock")
    print("3. Ajouter une pièce")
    print("4. Fermer le garage")
    
    choix = input("Ton choix (1-4) : ")
    
    if choix == "1":
        nom = input("Nom du client : ")
        huile = int(input("Prix huile : "))
        filtre = int(input("Prix filtre : "))
        main = int(input("Main d'oeuvre : "))
        total = huile + filtre + main
        total_journee = total_journee + total
        print(f"DEVIS POUR {nom} : {total} FCFA")
        
    elif choix == "2":
        print("\nStock actuel :")
        for piece in stock:
            print(f"- {piece}")
            
    elif choix == "3":
        nouvelle = input("Nouvelle pièce : ")
        stock.append(nouvelle)
        print(f"{nouvelle} ajoutée !")
        
    elif choix == "4":
        print(f"\nFERMETURE. Tu as gagné {total_journee} FCFA aujourd'hui !")
        break
    else:
        print("Choix invalide, tape 1, 2, 3 ou 4")