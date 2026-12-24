import pandas as pd
import matplotlib.pyplot as plt


# Je veux lire les données d'un fichier db
df = pd.read_csv(
    r'C:\Users\HP\OneDrive\Desktop\DATA_IA_ODC\data\cours\Data\Jour-4\donnees\transactions_propres.csv'
)

# Histogramme des montants
fig, ax_hist = plt.subplots(figsize=(8, 4))
ax_hist.hist(df["montant_gnf"], bins=50)
ax_hist.set_title("Distribution des montants des transactions")
ax_hist.set_xlabel("Montant (GNF)")
ax_hist.set_ylabel("Nombre de transactions")
plt.show()

