import math
x1=float(input("entre une numbre x1 :"))
y1=float(input("entre une numbre y1 :"))
x2=float(input("entre une numbre x2 :"))
y2=float(input("entre une numbre y2 :"))
g=(x2-x1)**2+(y2-y1)**2
distance= math.sqrt(g)
print(f" distance = {distance:.2f}") 