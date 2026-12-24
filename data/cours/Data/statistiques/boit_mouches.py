import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(
    r'C:\Users\HP\OneDrive\Desktop\DATA_IA_ODC\data\cours\Data\Jour-4\donnees\transactions_propres.csv'
)

fig, ax_boxplt = plt.subplots(figsize=[9, 4.2])
sns.boxplot(data=df, x="type_operation", y="montant_gnf", ax=ax_boxplt)
ax_boxplt.set_yscale("log")
ax_boxplt.set_title("Montant par type dOperation ")
ax_boxplt.set_ylabel("Montant en GNF ")

plt.show()