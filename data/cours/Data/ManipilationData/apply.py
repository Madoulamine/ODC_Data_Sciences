import pandas as pd
import openpyxl 

df = pd.DataFrame(  
    {
        "Nom": ["Lamine, Moussa", 
                "Mariame, Asmaou",
                "Aliou, Saliou",
                "Marly, Oumou",
                "Aziz, Boubacar"],
        "Age": [25, 15,40, 20, 23],
        "Sexe": ["homme", "femme", "homme", "femme", "homme"]
    }
)

df.to_excel("data.xlsx", index=False)  # Sauvegarde le DataFrame dans un fichier Excel qui est data.xlsx


print(df.shape, "\n",df)