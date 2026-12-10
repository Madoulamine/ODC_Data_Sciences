objectif = 10000000
personnes = 35
depot = 100000

total = 0
mois = 0
for i in range(12):
    total += personnes * depot
    mois += 1
    if total >= objectif:
        break
print(f"Objectif atteint en {mois} mois")
print(f"Montant total : {total} GNF")