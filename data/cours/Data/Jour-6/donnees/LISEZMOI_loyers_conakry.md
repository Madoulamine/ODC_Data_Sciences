# Loyers à Conakry : dictionnaire des données

Annonces de location publiées entre janvier 2023 et juin 2025 à Conakry, Dubréka et Coyah.
Données simulées pour la formation : les quartiers sont réels, les annonces et les loyers ne le sont pas.
Le fichier est volontairement brut : à vous de trouver ses défauts.

| Colonne | Description |
|---|---|
| `id_annonce` | Identifiant de l'annonce |
| `date_publication` | Date de publication (AAAA-MM-JJ) |
| `commune` | Commune |
| `quartier` | Quartier |
| `type_logement` | chambre-salon, studio, appartement, maison, villa |
| `surface_m2` | Surface habitable déclarée (m²) |
| `nb_pieces` | Nombre de chambres et pièces principales |
| `nb_salles_de_bain` | Nombre de salles de bain |
| `etage` | Étage (0 = rez-de-chaussée) |
| `meuble`, `climatisation`, `groupe_electrogene`, `gardien`, `parking` | oui ou non |
| `acces_eau` | SEG (réseau public), forage ou citerne |
| `etat` | à rénover, bon, neuf |
| `source_annonce` | agence, particulier, réseau social |
| `distance_kaloum_m` | Distance au centre de Kaloum (mètres) |
| `caution_mois` | Nombre de mois d'avance demandés à l'entrée |
| `loyer_mensuel` | Loyer mensuel, dans la devise indiquée (cible) |
| `devise` | GNF ou USD |

Pour le TP, 1 dollar = 8 600 GNF (taux fixé pour l'exercice, pas un cours officiel).
