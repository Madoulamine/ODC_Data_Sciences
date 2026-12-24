import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    r'C:\Users\HP\OneDrive\Desktop\DATA_IA_ODC\data\cours\Data\Jour-4\donnees\transactions_propres.csv',
    parse_dates=["date_heure"],
)

volume_jour = df.set_index("date_heure")["montant_gnf"].resample("D").sum()
fig, ax_ligne = plt.subplots(figsize=[10, 4])
ax_ligne.plot(volume_jour.index, volume_jour.values, color="blue", marker="o")
ax_ligne.set_title("Volume des transactions par jour")
ax_ligne.set_xlabel("Date")
ax_ligne.set_ylabel("Volume des transactions (GNF)")

plt.show()
