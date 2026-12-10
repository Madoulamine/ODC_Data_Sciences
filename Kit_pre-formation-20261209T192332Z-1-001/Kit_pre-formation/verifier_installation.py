"""
Vérification de l'installation – Formation Data Science & IA (Orange Digital Center)
Formateur : Djiba KABA – dkaba9079@gmail.com

Lancer, avec l'environnement virtuel activé :
    python verifier_installation.py

Puis envoyer une capture d'écran du résultat au formateur.
"""
import importlib
import platform
import shutil
import subprocess
import sys

OK, KO, ATT = "[ OK ]", "[ÉCHEC]", "[ !! ]"
problemes = 0

print("=" * 64)
print(" Vérification de l'installation – Data Science & IA")
print("=" * 64)

# 1. Python
v = sys.version_info
version = f"{v.major}.{v.minor}.{v.micro}"
if (v.major, v.minor) == (3, 13):
    print(f"{OK} Python {version}")
elif (v.major, v.minor) in ((3, 11), (3, 12)):
    print(f"{ATT} Python {version} : fonctionne, mais la version demandée est 3.13")
else:
    print(f"{KO} Python {version} : installe Python 3.13 (voir le guide, étape 2)")
    problemes += 1

# 2. Environnement virtuel
if sys.prefix != sys.base_prefix:
    print(f"{OK} Environnement virtuel actif : {sys.prefix}")
else:
    print(f"{KO} Aucun environnement virtuel actif (voir le guide, étape 5)")
    problemes += 1

# 3. Bibliothèques
biblios = [
    ("numpy", "numpy"), ("pandas", "pandas"), ("matplotlib", "matplotlib"), ("seaborn", "seaborn"),
    ("scipy", "scipy"), ("scikit-learn", "sklearn"), ("jupyter", "notebook"), ("ipykernel", "ipykernel"),
    ("streamlit", "streamlit"), ("lightgbm", "lightgbm"), ("xgboost", "xgboost"),
]
for nom, module in biblios:
    try:
        m = importlib.import_module(module)
        print(f"{OK} {nom:<14} {getattr(m, '__version__', '')}")
    except Exception:
        print(f"{KO} {nom:<14} manquant : pip install -r requirements.txt")
        problemes += 1

# 4. TensorFlow (recommandé dès maintenant, obligatoire au module 6)
try:
    import os
    os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
    tf = importlib.import_module("tensorflow")
    print(f"{OK} tensorflow     {tf.__version__}")
except Exception:
    print(f"{ATT} tensorflow     pas encore installé (étape 7 du guide, avant le module 6)")

# 5. Git
if shutil.which("git"):
    sortie = subprocess.run(["git", "--version"], capture_output=True, text=True).stdout.strip()
    nom = subprocess.run(["git", "config", "--global", "user.name"], capture_output=True, text=True).stdout.strip()
    print(f"{OK} {sortie}" + (f" (utilisateur : {nom})" if nom else ""))
    if not nom:
        print(f"{ATT} Git n'est pas configuré : voir le guide, étape 4")
else:
    print(f"{KO} Git introuvable (voir le guide, étape 4)")
    problemes += 1

# 6. Petit calcul de contrôle
try:
    import numpy as np
    import pandas as pd
    from sklearn.linear_model import LinearRegression
    x = np.arange(10).reshape(-1, 1)
    y = 3 * x.ravel() + 2
    m = LinearRegression().fit(x, y)
    assert abs(m.coef_[0] - 3) < 1e-6
    pd.DataFrame({"a": [1, 2]}).describe()
    print(f"{OK} Calcul de contrôle (NumPy, pandas, scikit-learn)")
except Exception as e:
    print(f"{KO} Calcul de contrôle : {e}")
    problemes += 1

print("-" * 64)
print(f" Système : {platform.system()} {platform.release()} ({platform.machine()})")
if problemes == 0:
    print(" Tout est prêt. Envoie une capture d'écran de cette fenêtre au formateur.")
else:
    print(f" {problemes} problème(s) à corriger. Reprends les étapes indiquées,")
    print(" puis relance ce script. En cas de blocage : dkaba9079@gmail.com")
print("=" * 64)
