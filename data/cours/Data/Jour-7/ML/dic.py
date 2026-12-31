import diction
from diction import classeur
x=diction.trier(classeur, 1111)
print(x)

dict_1 = {
    "Guinnee": "Conakry",
    "Mali": "Bamako",
    "Senegal": "Dakar",
    "France": "Paris",
    "Angletter": "Londres",
    "Portugal": "Benfica",
    "Espagne": "Madrid",
}
listes_keys = ["Togo", "Cote d'ivoir"]
listes_values = [45, 67]

#for k, v in dict_1.items():
    #print(k, ":", v)

#print(dict_1.get("Guinnee"))
#print(dict_1.fromkeys(listes_keys, "defaut"))


#Listes simples vides et en parcourant celle-ci, on ajout les carree des nbrs dans cette listes
listes_simple = []
for i in range(10):
    listes_simple.append(i**2)

print(listes_simple)


#Listes comprehensions où on ecrit une boucle dans la liste directement et c'est plus rapide qu'une liste simple
liste_comprehension = [i**2 for i in range(10)]
print("Listes_comprehensions_2: ",liste_comprehension)

liste_comprehension_2 = [[i+j for i in range(2)] for j in range(4)]
print("Listes_comprehensions_2: ", liste_comprehension_2)
