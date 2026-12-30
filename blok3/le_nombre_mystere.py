
x=0
N=0
while N!=37:
    N=int(input("entre une nombre:"))
    x+=1
    if N<37:
        print("Trop petite")
    elif N==37:
         break
    else:
        print("Trop grand")
   
print(f"bravo, trouve en {x} essais")
     
    