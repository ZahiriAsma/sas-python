"""def double(x):
    return x*2
assert(double(4))==8
assert(double(3))==6
print("tout les vrais")"""
def montionNote(note):
    if note >= 16:
     return("Très bien")
    elif note >= 14:
        return("Bien")
    elif note >= 12:
        return("Assez bien")
    elif note >= 10:
       return("Passable")
    else:
        return("Non admis")
print(montionNote(8))
