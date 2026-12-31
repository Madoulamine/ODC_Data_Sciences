# Pannes des sites télécoms : dictionnaire des données

3 000 sites d'un opérateur télécom en Guinée. Données simulées pour la formation.
Une ligne par site ; la cible indique si le site est tombé en panne dans les 30 jours suivants.

| Colonne | Description |
|---|---|
| `id_site` | Identifiant du site |
| `region`, `zone` | Région ; zone urbaine ou rurale |
| `alimentation` | réseau EDG, hybride, solaire et groupe |
| `age_equipement_ans` | Âge de l'équipement principal (années) |
| `jours_depuis_maintenance` | Jours depuis la dernière maintenance |
| `nb_pannes_12_mois` | Nombre de pannes sur les 12 derniers mois |
| `coupures_reseau_h_mois` | Heures de coupure du réseau électrique par mois |
| `temperature_moyenne` | Température moyenne du site (°C) |
| `autonomie_batterie_h` | Autonomie des batteries (heures) |
| `trafic_go_jour` | Trafic data écoulé (Go par jour) |
| `distance_technicien_km` | Distance au technicien le plus proche (km) |
| `panne_30_jours` | 1 si panne dans les 30 jours, 0 sinon (cible) |
