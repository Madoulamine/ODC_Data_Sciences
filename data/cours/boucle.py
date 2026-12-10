#Calculez la moyenne de conso dans moyenne, sans utiliser sum() : faites l'accumulation avec une boucle, puis divisez par le nombre d'éléments.
# conso = [7.3, 8.1, 6.9, 9.2, 7.8]
# total = 0
# for valeur in conso:
#     total += valeur
# moyenne = total / len(conso)
# print(f"La moyenne de conso est: {moyenne}")

#omptez dans nb_mois_forts le nombre de mois où la consommation dépasse la moyenne calculée à l'exercice précédent.

nb_mois_forts = 0
conso = [7.3, 8.1, 6.9, 9.2, 7.8]
total = 0
for valeur in conso:
    total += valeur
moyenne = total / len(conso)
print(f"La moyenne de conso est: {moyenne}")
for i in range(len(conso)):
    if conso[i] > moyenne:
        nb_mois_forts += 1
print(f"Le nombre de mois où la consommation dépasse la moyenne est: {nb_mois_forts}")
