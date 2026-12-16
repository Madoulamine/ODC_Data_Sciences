import numpy as np

#Faire les statistiques avec numpy
taille = np.round(np.random.normal(1.51, 0.3, 5), 2)
poids = np.round(np.random.normal(15, 6, 5), 2)

print("taille: ", taille)
print("poids: ", poids)

print("\n")
#nous allons mettre ces tableaux là dans un même tableau
np_conakry = np.column_stack((taille, poids))
print("taille et poids: ",np_conakry)
print("\n")

print(np_conakry[0])
print(np_conakry.shape)
print("\n")

print(np.nanmax(taille), np.nanmax(poids))