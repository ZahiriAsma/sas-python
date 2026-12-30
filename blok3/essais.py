"""t=0
for n in range(4):
    t+=n
print(f"total: {t}" )
n = 1
while n <= 3:
    n = n + 1
print("n à la sortie :", n)

for n in range(1, 10):
    if n == 4:
        continue
    if n == 8:
        break
    print(n)"""
while True:
    mot = input("Tape un mot : ")

    if mot == "stop":
        break

    print("Tu as écrit :", mot)

print("Programme terminé.") 