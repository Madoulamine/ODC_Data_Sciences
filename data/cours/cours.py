data_go = 0.5

if data_go < 1:
    category = "Faible"
elif data_go < 10:
    category = "Moyenne"
else:
    category = "Élevée"
print(f"La categorie de donnees est: {category}")