
prix = float(input("Prix au compteur : "))
heure = int(input("Heure (0 à 23) : "))

if prix < 0 or heure < 0 or heure > 23 :
    print("Erreur : prix ou heure invalide")

elif heure >= 20 or heure < 6:
    prix_a_payer = prix * 1.5
    print(f"À payer : {prix_a_payer:.2f} DH")

else:
    prix_a_payer = prix
    print(f"À payer : {prix_a_payer:.2f} DH")






















