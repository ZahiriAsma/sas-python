Article= input("entre le nom de l'article")
prix=float(input("entre le prix"))
quantite=int(input("entre le quantite"))
remise_en =float(input("entre le remise"))
total=quantite*prix
remise=(total*remise_en)/100
A_payer=total-remise
print(f"{quantite} X {Article}")
print(f"total:{total:.2f}")
print(f"remise:{remise :.2f}")
print(f"A payer:{A_payer :.2f}")