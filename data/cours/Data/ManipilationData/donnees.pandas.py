from pathlib import Path

import pandas as pd

# Le chemin est construit depuis l'emplacement de ce script.
dossier_donnees = Path(__file__).resolve().parent.parent / "donnees"
data = pd.read_csv(dossier_donnees / "transactions.csv")
print(data.head())  # Affiche les premières lignes du DataFrame

