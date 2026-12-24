import numpy as np 
import pandas as pd

# arr = np.array([12, 13, 24, 45, 23, 90, 44, 89, 109, 330])
#print(arr.mean())
#print(arr.std())


listes = [11, 12, 13, 24, 45, 23, 90, 44, 89, 109, 330]
#print(np.median(listes))
#print(np.mean(listes))

arr = np.array(listes)
#print(arr.median(listes))
print("quantille: ", arr)


ser = pd.Series(listes)
print("La median ", ser.median())
print("La moyenne ", ser.mean())
print(sorted(listes)) # ordonnee les valeurs par ordre croissant




