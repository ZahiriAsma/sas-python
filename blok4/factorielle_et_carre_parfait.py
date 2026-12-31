def factorielle(n):
    s=1
    for n in range(1,n+1):
        s*=n
    return s
print(factorielle(0))

"""
import math
def est_carre_parfait(nombre):
    racine= math.sqrt(nombre)
    if racine*racine==nombre:
        return True
    else:
        return False
print(est_carre_parfait(49))
print(est_carre_parfait(50))
print(est_carre_parfait(0))"""

def est_carre_parfait(nombre):
    for i in range(nombre + 1):
        p = i * i
        if p == nombre:
            return True 
           
    return False
print(est_carre_parfait(49))
print(est_carre_parfait(50))
print(est_carre_parfait(0))


