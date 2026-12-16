import pandas as pd

df = pd.read_csv("C:\\Users\\HP\\OneDrive\\Desktop\\DATA_IA_ODC\\data\\cours\\Data\\donnees\\agents.csv")
#print(df, "\n\n")
df_colon = df[["id_agent"]]
print(df_colon)

b=df[df["plafond_journalier_gnf"]>5000000]
print(b)

 