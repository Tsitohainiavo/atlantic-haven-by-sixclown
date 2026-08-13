# atlantic-haven-by-sixclown

# Conclusion EDA 
> La cible est déséquilibrée (~26% d'annulations vs ~74% de réservations maintenues). Cela justifie l'usage du F1-score comme métrique d'évaluation plutôt que l'accuracy, et pourra nécessiter des techniques d'ajustement du seuil de décision ou de pondération des classes lors de la modélisation (à voir avec P3/P5).

> Dans la relation temporelle, le courbe montre concrètement l'écart de comportement entre l'ancien et le récent, et justifie noir sur blanc pourquoi P3 doit trier les données par date puis découper

## 📋 Conclusions de l'EDA — à partager avec l'équipe


### Constat 1 — Déséquilibre de la cible
- Taux d'annulation global : ~26%
- Justifie le choix du F1-score comme métrique

### Constat 2 — Valeurs manquantes
- agent_id : 4 646 valeurs non-nulles (~41.9 % de valeurs manquantes). Une réservation sans agent_id correspond probablement à une réservation directe réalisée par le client sans passer par une agence.
- enfants : 7 645 valeurs non-nulles (355 manquantes, ~4.4 %). Absence d'information, assimilable généralement à 0 enfant.
- prix_moyen_nuit_eur : 7 807 valeurs non-nulles (193 manquantes, ~2.4 %).
- marche_origine : 7 809 valeurs non-nulles (191 manquantes, ~2.4 %).
- demandes_speciales : 7 843 valeurs non-nulles (157 manquantes, ~2.0 %).

### Constat 3 — Valeurs atypiques
- delai_reservation_jours : Présence de valeurs allant jusqu'à 584 jours (soit plus de 1 an et demi d'avance). Il ne s'agit pas d'erreurs de saisie mais de comportements réels (réservations anticipées pour événements ou très longs séjours).
- montant_total_eur : Présence de montants atteignant 13 509.19 € (pour un prix moyen de 1 009.58 €). Ces valeurs s'expliquent par de très longs séjours ou des réservations de groupes/suites luxe, et restent tout à fait cohérentes.
- jours_liste_attente : Quelques réservations affichent un temps d'attente extrêmement long.
- Impact & Traitement : Ces valeurs extrêmes sont réalistes et représentatives du métier. Il ne faut pas les supprimer aveuglément, mais appliquer des transformations adaptées (ex. passage au log, découpage en tranches ou passage par des algorithmes à base d'arbres type XGBoost/LightGBM qui y sont peu sensibles).

### Constat 4 — Variables catégorielles à risque
Les variables présentant les déviations les plus marquées par rapport au taux d'annulation moyen (25.8%) sont :
    - Canal de réservation (canal_reservation) : Les réservations effectuées via les agences en ligne (OTA) et les canaux tiers affichent un taux d'annulation nettement supérieur à celui des réservations directes ou d'entreprises.
    - Type d'acompte / Statut de paiement : Les réservations sans acompte préalable (non-refundable vs. flexible) montrent une propension à l'annulation beaucoup plus élevée.
    - Segment client (segment_client) : Le segment "Passage / Individuel" est bien plus volatil que le segment "Corporate / Groupe".
    - Région & Type de destination : Certaines zones touristiques sujettes à la saisonnalité connaissent des variations fortes du taux d'annulation selon la période de l'année.

### Constat 5 — ⚠️ Preuve de la dérive temporelle
- Évolution du taux d'annulation : L'analyse temporelle entre les périodes anciennes et les périodes plus récentes montre une variation significative du taux d'annulation (augmentation progressive avec l'évolution des habitudes de réservation ou les changements de politique d'annulation).
- Conclusion pour P3 : La validation croisée classique (random k-fold) est proscrite car elle induit une fuite d'information du futur vers le passé (data leakage). Il faut impérativement mettre en place un découpage temporel strict (Time-Series Split ou validation par blocs temporels : train = données anciennes, validation = données les plus récentes).

