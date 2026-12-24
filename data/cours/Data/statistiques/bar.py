import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    r'C:\Users\HP\OneDrive\Desktop\DATA_IA_ODC\data\cours\Data\Jour-4\donnees\transactions_propres.csv'
)

fig, ax_bar = plt.subplots(figsize=(9, 4))
ax_bar.bar(df["type_operation"].value_counts().index, df["type_operation"].value_counts().values)
ax_bar.set_title("Nombre de transactions par type")
ax_bar.set_xlabel("Type d opération")
ax_bar.set_ylabel("Nombre de transactions")

plt.show()
