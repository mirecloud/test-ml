# Cadrage — Zones chaudes de la criminalité

## 1. Le besoin
Mme Tremblay a l'impression que les actes criminels déclarés ne respectent pas les frontières des postes de quartier (PDQ) : un secteur très actif pourrait être partagé entre deux PDQ et passer inaperçu dans les statistiques de chacun.

Elle souhaite un outil interactif qui montre où les actes se concentrent réellement, et qui indique, pour une adresse donnée, à quelle zone elle appartient et ce qui s'y passe.

Cet outil lui permettra d'identifier les zones présentant une forte concentration de crimes afin de mieux orienter la répartition des patrouilles et d'affecter les ressources disponibles aux secteurs qui en nécessitent davantage.

## 2. Questions pour la prochaine réunion

1. Pour une adresse, voulez-vous savoir dans quelle zone elle se trouve,
   ou ce qui s'est passé dans un rayon autour d'elle ?
   → Zone : on découpe la ville en zones à partir des actes (K-means).
     Rayon : simple comptage autour du point, sans modèle.

2. Quand vous regardez une zone, avez-vous besoin du nombre d'actes,
   de leur nature, ou des deux ?
   → Nombre : l'outil affiche un total. Nature : il affiche la répartition
     par catégorie.

3. Racontez-moi la dernière fois que vous avez réparti les patrouilles :
   quelles informations aviez-vous, et laquelle vous a manqué ?
   → Sa réponse indique ce que l'outil doit montrer en premier.

4. Sur quelle période la carte doit-elle porter : toutes les années
   depuis 2015, ou seulement les plus récentes ?
   → Toutes les années : on entraîne sur les actes de 2015 à 2026, les zones
     montrent les secteurs chauds historiques. Récentes : on entraîne sur
     les 12 derniers mois, les zones montrent les secteurs chauds actuels.

5. Comment utiliserez-vous ces informations pour affecter vos ressources ?
   → Si elle a 6 équipes de patrouille, on choisit K = 6,
     pour que chaque équipe ait une zone à couvrir.

6. Pouvez-vous nous fournir les effectifs de patrouille par PDQ ?
   → Oui : la fiche de chaque zone affiche le ratio actes / agents.
     Non : elle affiche seulement le nombre et la nature des actes.


## 3. Ce que la démonstration présentera

1. **Une carte interactive des zones** : la ville sera découpée en six zones géographiques déterminées à partir de la localisation des actes criminels déclarés, indépendamment des frontières des PDQ. Chaque zone sera colorée selon sa concentration d'actes criminels.

2. **Une fiche descriptive de chaque zone** : elle présentera le nombre d'actes criminels déclarés, leur répartition par catégorie et selon les moments de la journée, les PDQ qui couvrent la zone (avec leur part des actes), et le ratio actes / agents si les effectifs sont fournis.

3. **Une recherche par adresse** : l'utilisateur pourra saisir une adresse afin d'identifier la zone à laquelle elle appartient et consulter sa fiche descriptive.

Ces trois fonctionnalités permettront à Mme Tremblay de disposer d'un outil d'aide à la décision pour mieux répartir les patrouilles en fonction de la concentration des actes criminels déclarés.

## 4. Hors périmètre de la démonstration

- La visualisation des actes criminels déclarés dans un rayon personnalisable autour d'une adresse. Cette fonctionnalité pourra être ajoutée si la réponse à la question 1 confirme ce besoin.
- La prévision des actes criminels futurs.
- L'affectation automatique des patrouilles.


## 5. Critères de réussite

| Critère | Mesure | Seuil de réussite |
|---|---|---|
| Stabilité des zones | ARI entre deux entraînements sur les mêmes données, avec des initialisations différentes | ≥ 0,9 |
| Utilité opérationnelle | Pendant la démonstration, Mme Tremblay identifie la zone la plus sous-dotée à partir des effectifs fournis | Sans aide, en moins de 2 minutes |

Situation actuelle : les agents sont affectés selon l'horaire, sans tenir compte du volume de crimes par secteur ni par quart.
Décision rendue possible : à chaque quart, répartir les agents disponibles entre 6 zones en proportion des actes prévus (zone × quart).
Mesure de succès : l'écart du rapport agents/actes entre les zones passe de ~4× à < 1,5× (situation de départ mesurée sur 2024, avec les effectifs fournis par la cliente).


## 6. Risques et limites

| Risque | Description | Mesure |
|---|---|---|
| Biais de surveillance | Les zones plus patrouillées enregistrent plus d'actes constatés ; la carte suivante les montre encore plus chaudes, ce qui attire encore plus de patrouilles (boucle). | Validation humaine avant toute réaffectation ; suivre à part les catégories déclarées par les victimes (vols de véhicule, introductions), moins sensibles aux patrouilles. |
| Mauvaise interprétation | Une forte concentration d'actes ne signifie pas forcément un besoin proportionnel en agents : la nature des actes compte. | La fiche affiche la nature des actes, pas seulement leur nombre ; le ratio cible reste une décision de Mme Tremblay. |
| Actes sans localisation | Environ 1 acte sur 6 n'a pas de coordonnées (anonymisation) : les zones décrivent seulement les actes localisés. | Afficher cette limite sur la carte et dans la fiche. |