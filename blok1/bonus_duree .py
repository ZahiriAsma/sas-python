duree = int(input("Durée en sec : "))
heures = duree // 3600
reste = duree % 3600
min = reste // 60
sec = reste % 60

print(f"{heures} h {min} min {sec} s")