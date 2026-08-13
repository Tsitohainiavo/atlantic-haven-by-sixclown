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
- Lister les colonnes avec le plus d'outliers et si elles semblent être des erreurs ou des cas réalistes

### Constat 4 — Variables catégorielles à risque
- Lister les catégories (canal, type d'acompte, région...) où le taux d'annulation dévie le plus de la moyenne

### Constat 5 — ⚠️ Preuve de la dérive temporelle
- Rappeler la différence de taux d'annulation entre période ancienne et récente (calculée en section 9)
- **Conclusion à transmettre à P3** : la validation doit être temporelle (train = données anciennes, validation = données les plus récentes), pas une validation croisée aléatoire

### Recommandations pour l'équipe
- **Pour P3 (validation)** : ...
- **Pour P4 (feature engineering)** : quelles variables dérivées des dates/du prix/de l'historique semblent prometteuses d'après cette EDA
- **Pour toi plus tard (interprétation)** : quelles variables tu t'attends à voir ressortir comme importantes dans le modèle final, pour pouvoir comparer avec les résultats obtenus
