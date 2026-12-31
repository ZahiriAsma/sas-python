def calcul_total(prix, remise=0, frais=5):
    total=prix+frais-((prix*remise)/100)
    return total
print(calcul_total(100,frais=0))