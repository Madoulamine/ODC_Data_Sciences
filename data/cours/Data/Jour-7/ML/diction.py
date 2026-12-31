#mon classeur
classeur = {
    "positif": [],
    "negatif": []
}

nombres = [12, 23, 34, 97, -45, -21, -82]

#une fonction 
def trier(classeur, nombres):
    if nombres >= 0:
        classeur["positif"].append(nombres)
    else:
        classeur["negatif"].append(nombres)

    return classeur

for nbr in nombres:
    trier(classeur,nbr)

print("Mon classeur est Classeur = { ","Positifs = ",classeur["positif"], "\n ","Negatifs = ", classeur["negatif"], "\n }")
print(trier(classeur, 4))

