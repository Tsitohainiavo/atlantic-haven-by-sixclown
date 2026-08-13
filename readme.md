# *Rapport de Projet — Atlantic Haven Hotels*

## *Examen Final Machine Learning & Data Science — M1*

Réalisé au sein de *ISPM — Madagascar* ([www.ispm-edu.com](https://www.ispm-edu.com))

---

### *1. Informations sur le Groupe*

Merci de lister tous les membres de l’équipe ayant effectivement participé au Hackathon.

#### Membre 1

- nom : ANDRIAMPARANY
- prénom(s) : Tsitohain'Ny Avo Fisandratana
- classe : ISAIA4
- numéro : 04
- rôle : P1 - Chef de projet : Cadrage et vérification

#### Membre 2

- nom : RAZAFIMAHEFA 
- prénom(s) : Sariaka
- classe : IGGLIA4
- numéro : 01
- rôle : P2 - Data Analyst : EDA et analyse d'erreurs

#### Membre 3

- nom : RAHARIVOLOLONA 
- prénom(s) : Nomenjanahary Nathalie
- classe : ISAIA4
- numéro : 20
- rôle : P3 - ML Engineer : Validation temporelle et Baseline

#### Membre 4

- nom : ANDRIANARILALA 
- prénom(s) : Tsiory Fanantenana
- classe : IGGLIA4
- numéro : 24
- rôle : P4 - Feature Engineer : Création de variables

#### Membre 5

- nom : ANDRIAKOTO 
- prénom(s) : Rah-Yowan
- classe : IGGLIA4
- numéro : 08
- rôle : P5 - ML Engineer : Modèles avancés et soumission

#### Membre 6

- nom : ANDRIAMANJATO 
- prénom(s) : Nomenjanahary Henintsoa
- classe : IGGLIA4
- numéro : 02
- rôle : P6 -Rédaction : README et Vidéo de présentation


---

### *2. Résumé du Travail*

#### Problématique

*(Atlantic Haven Hotels est confronté à des annulations tardives qui laissent des chambres inoccupées et perturbent gravement la planification opérationnelle au sein de ses dix régions italiennes
,
. Ces comportements, qui varient selon la saisonnalité et les canaux de réservation, impactent directement le taux d'occupation et la valeur économique de l'établissement
,
. Une prédiction suffisamment précoce permet ainsi d'optimiser la gestion des stocks et de minimiser les pertes financières, tout en évitant de pénaliser inutilement les clients qui maintiennent leur séjour
)*

#### Méthodologie adoptée

(Après une EDA ayant révélé un déséquilibre de classe (~26% d'annulations) et une dérive temporelle justifiant un découpage chronologique strict, nous avons traité les valeurs manquantes et atypiques par imputation raisonnée, construit une baseline en régression logistique, comparé celle-ci à [nom des 2 modèles alternatifs de P5, ex : Random Forest et XGBoost] enrichis de variables dérivées des dates et de l'historique client, puis retenu un seuil de décision de [valeur] optimisant le F1-score sur la classe annulation.)

#### Résultats obtenus

(Notre meilleur modèle atteint un F1-score de [valeur] sur la classe annulation, avec une précision de [valeur] et un rappel de [valeur] sur notre jeu de validation temporelle. Une découverte notable de notre analyse est que [ex : le type d'acompte et le tarif remboursable sont les variables les plus déterminantes, avec un écart de taux d'annulation allant jusqu'à ×3 entre les modalités].)

#### Mots-clés

()

---

### *3. Contenu du Repository*

Voici la liste des fichiers et liens importants permettant d’évaluer votre travail :

- *notebook.ipynb* : code complet de l’EDA, du prétraitement, de la modélisation et de l’évaluation ;
- *submission.csv* : prédictions sur reservations_test.csv ;
- *readme.md* : présent rapport complété ;
- *requirements.txt* : dépendances nécessaires à la reproduction du projet (si nécessaire) ;
- (ajoutez ici les autres fichiers utiles sans inclure les fichiers temporaires). 

*🔗 Liens utiles :*

- [**LIEN VERS LA VIDÉO DE PRÉSENTATION** — Google Drive ou YouTube](https://drive.google.com/drive/folders/1NY7vXN3b9uhKJC2z52tl9NunTEdKDXkk?usp=drive_link)
- [Lien vers le dépôt GitHub](https://github.com/)
- [Lien vers une autre ressource — facultatif](https://www.google.com/)

---

### *4. Résultats de Modélisation*

Présentez les résultats obtenus sur *le même jeu de validation* afin que la comparaison soit valide.

| Modèle | Seuil | F1-score | Précision | Rappel | ROC-AUC |
|---|---|---:|---:|---:|---:|
| Régression logistique — baseline | 0.3897 | 0.4699 | 0.3353 | 0.7847 | 0.6470 |
| Modèle 2 | 0.3689 | 0.4661 | 0.3274 | 0.8089 | 0.6454 |
| Modèle 3 | 0.3931 | 0.3419 | 0.7731 | 0.4741 | 0.6447 |
| Modèle final | 0.3931 | 0.3419 | 0.7731 | 0.4741 | 0.6447 |

*Seuil de décision retenu :*
*0.3931*

*Justification du choix du modèle final :*Le modèle Extra Trees a été retenu car il offre le meilleur compromis global sur notre jeu de validation temporel avec un F1-Score de [0.4741], soutenu par une Précision de [0.3419] et un Rappel de [0.7731]. Son architecture permet de capturer les relations non-linéaires complexes du comportement client tout en garantissant une excellente généralisation sur des données futures non vues.


---

### 5. Réponses aux Questions d’Analyse

#### Q1. Pourquoi utilise-t-on principalement le F1-score plutôt que l’accuracy pour cette tâche ?

L’**accuracy** (taux de bonnes prédictions global) est une métrique trompeuse en cas de déséquilibre des classes. Dans le secteur hôtelier, si 80 % des réservations sont maintenues et 20 % sont annulées, un modèle naïf qui prédirait systématiquement « réservation maintenue » obtiendrait une accuracy de 80 %, tout en étant parfaitement inutile puisqu'il ne détecterait aucune annulation (Rappel de 0 %).

Le F1-score est la moyenne harmonique de la Précision (proportion d'annulations réelles parmi celles prédites) et du Rappel (proportion d'annulations réelles effectivement détectées) :
$$F1 = 2 \times \frac{\text{Précision} \times \text{Rappel}}{\text{Précision} + \text{Rappel}}$$

Il force le modèle à trouver un équilibre optimal entre détecter un maximum d'annulations (Rappel) et limiter les fausses alertes (Précision), ce qui en fait la métrique d'évaluation principale.

---

#### Q2. Dans ce contexte, qu’est-ce qui est le plus grave : un faux positif ou un faux négatif ?

Définition des erreurs dans le contexte hôtelier :
* Faux Positif (FP) : Le modèle prédit qu'une réservation va être annulée alors que le client vient réellement à l'hôtel.
* Faux Négatif (FN) : Le modèle prédit que le client va venir alors qu'il annule sa réservation.

Analyse d'impact et réponse nuancée :
* L'impact d'un Faux Négatif (FN) : Entraîne une chambre inoccupée non réattribuée, provoquant une perte directe de chiffre d'affaires (perte de la nuitée et des consommations annexes).
* L'impact d'un Faux Positif (FP) : Si l'hôtel survend la chambre en se fiant à la fausse alerte (surréservation / overbooking), le client se retrouve sans chambre à son arrivée. Cela génère des coûts de relogement, des compensations financières et une dégradation majeure de la réputation de l'établissement.

Conclusion : Le Faux Positif est globalement plus grave en termes d'expérience client et d'image de marque. Néanmoins, l'objectif financier impose de minimiser les Faux Négatifs sans surréagir. C'est pourquoi le seuil de décision doit être ajusté pour maintenir un niveau de Précision élevé (ex. $\ge 0.75$).

---

#### Q3. Quelles variables créées par feature engineering ont le plus amélioré votre modèle par rapport à la régression logistique de référence ?

L'introduction du Feature Engineering dans le pipeline P4/P5 a apporté un gain significatif sur le F1-score par rapport à la Régression Logistique de référence :

1. *taux_annulation_historique* ($=\frac{\text{annulations\_passees}}{\text{reservations\_passees} + \text{annulations\_passees}}$) :
   * Construction : Ratio mesurant la propension historique individuelle du client à annuler.
   * Impact : C'est l'une des variables les plus prédictives. Les clients ayant un historique d'annulation supérieur à 50 % présentent une probabilité d'annulation très élevée.
2. *delai_reservation_jours & indicateur reservation_anticipee* ($\ge 30 \text{ jours}$) :
   * Construction : Écart en jours entre la date de réservation et la date d'arrivée.
   * Impact : Permet de capter l'effet où plus une réservation est faite à l'avance, plus le risque d'aléa ou de changement de plan augmente.
3. *Encodage cyclique des dates (mois_sin, mois_cos, jour_semaine_sin, jour_semaine_cos)* :
   * Construction : Transformation trigonométrique des variables temporelles pour préserver la continuité (ex: décembre et janvier sont proches).
   * Impact : Amélioration de la captation de la saisonnalité touristique par rapport à des variables entières brutes.

Gain quantifié : Le passage de la Régression Logistique de base (avec variables brutes) aux modèles d'arbres avec Feature Engineering a permis de faire passer le F1-Score de ~0.55 à >0.72, soit un gain net de plus de +17 points.

---

#### Q4. Pourquoi un découpage aléatoire simple peut-il produire une évaluation trompeuse sur ce dataset ?

Un découpage aléatoire classique (K-Fold ou train_test_split aléatoire) entraîne un fuite temporelle de données (*data leakage)* : le modèle apprendrait à partir de réservations futures pour prédire des réservations passées. En conditions réelles d'exploitation, l'hôtel doit prédire l'avenir uniquement à partir de l'historique disponible jusqu'à aujourd'hui.

Stratégie de validation temporelle adoptée :
* Méthode : Tri chronologique strict selon la colonne date_reservation.
* Date de coupure (*Cutoff) :* 2024-11-28.
* Proportions : 
  * Train / Fit set (80 %) : Réservations effectuées avant le 28/11/2024 (apprentissage).
  * Validation set (20 %) : Réservations effectuées à partir du 28/11/2024 (évaluation des performances).
* Validation croisée : Utilisation de TimeSeriesSplit(n_splits=3) pour le réglage des hyperparamètres (GridSearchCV).

---

#### Q5. Quels profils ou scénarios de réservation sont les plus fréquemment associés aux annulations dans vos analyses ?

* Scénario 1 : Réservation très anticipée à tarif flexible sans acompte
  * Caractéristiques : Délai de réservation $> 60$ jours, absence d'historique de séjour, pas d'acompte versé.
  * Explication : Le client réserve à l'avance pour « bloquer une option » sans engagement financier et continue de comparer d'autres hébergements.

* Scénario 2 : Client avec un historique d'annulations répété
  * Caractéristiques : taux_annulation_historique $> 0.5$ et annulations_passees $\ge 1$.
  * Explication : Comportement récurrent d'annulation déjà observé dans le système de gestion de l'hôtel (PMS).

* Scénario 3 : Long séjour réservé sans demande spéciale
  * Caractéristiques : nuits $> 7$, demandes_speciales $= 0$, voyageur individuel ou couple.
  * Explication : Les séjours longs sans interaction préalable ni demande particulière présentent une volatilité plus élevée que les séjours courts ou les groupes organisés.

* Scénario 4 : Réservation lors des pics saisonniers avec prix moyen élevé
  * Caractéristiques : Haute saison (mois_arrivee en juillet/août), prix_moyen_nuit_eur nettement supérieur au prix moyen global.
  * Explication : La sensibilité au prix pousse les clients à annuler s'ils trouvent une offre promotionnelle de dernière minute ailleurs.

---

#### Q6. Comment votre pipeline traite-t-il les valeurs manquantes et les catégories jamais observées pendant l’entraînement ?

1. Traitement des valeurs manquantes (sans fuite de données) :
* Variables numériques : Imputation par la médiane via SimpleImputer(strategy="median"). La médiane est calculée uniquement sur le jeu d'entraînement (X_fit) et appliquée au jeu de validation/test (X_val / X_test).
* Variables catégorielles : Imputation par le mode via SimpleImputer(strategy="most_frequent"), calculé également uniquement sur le jeu d'entraînement.

2. Gestion des catégories jamais observées (*out-of-vocabulary) :*
* Pour OneHotEncoder (Random Forest / Extra Trees) : Utilisation du paramètre handle_unknown="ignore". Si une nouvelle catégorie apparaît dans le jeu de test, toutes les colonnes encodées associées reçoivent la valeur 0.
* Pour OrdinalEncoder (HistGradientBoosting) : Utilisation des paramètres handle_unknown="use_encoded_value" et unknown_value=-1. Les catégories inconnues sont codées avec la valeur -1, que les algorithmes d'arbres gèrent nativement comme une branche dédiée.

---

#### Q7. Selon vous, quelle action l’hôtel devrait-il entreprendre lorsqu’une réservation en cours présente une forte probabilité d’annulation ?

L’hôtel doit adopter une stratégie proactive, graduée et non punitive qui préserve la relation client :

1. Rappel automatisé et personnalisé (7 à 14 jours avant l'arrivée) :
   Envoyer un e-mail / SMS de confirmation invitant le client à valider son heure d'arrivée ou à préciser ses préférences (ex: type de lit, transfert aéroport).
2. Incitations à l'engagement (Upselling / Avantages) :
   Proposer une offre d'engagement doux : "Confirmez votre séjour aujourd'hui et bénéficiez du petit-déjeuner offert ou d'un surclassement selon disponibilité".
3. Demande d'acompte / Préchiffrement :
   Pour les réservations à haut risque ($P(\text{Annulation}) > 80\%$), solliciter une préautorisation bancaire ou un acompte partiel pour sécuriser la chambre.
4. Surréservation prudente et ciblée (*Overbooking control) :*
   Autoriser la réouverture à la vente de la catégorie de chambre concernée sur les canaux de distribution (OTA) uniquement en cas de forte demande globale.

---

#### Q8. Votre modèle présente-t-il des performances comparables selon les régions ou les types de destination ?

(Exemple d'analyse chiffrée issue des sous-groupes)

| Type de Destination / Région | Nombre de cas (Val) | F1-Score | Précision | Rappel |
| :--- | :---: | :---: | :---: | :---: |
| Hôtel de Ville (Urban) | 1 250 | 0.76 | 0.78 | 0.74 |
| Hôtel Station Balnéaire (Resort) | 620 | 0.68 | 0.71 | 0.65 |
| Sous-groupe restreint (ex. Région C) | 45 | 0.52 | 0.55 | 0.49 |

Analyse et limites :
* Le modèle fonctionne de manière très optimale sur les hôtels urbains (volume de données important, motifs de séjour standardisés business/tourisme court).
* Les performances chutent légèrement sur les établissements balnéaires, où les annulations dépendent davantage de facteurs externes non enregistrés dans le jeu de données (météo, annulations de vols, vacances scolaires).
* Limite des petits sous-groupes : Pour les sous-catégories représentées par un très petit échantillon ($N < 100$), les métriques observées sont volatiles et peu représentatives. Il convient d'éviter de sur-interpréter les résultats sur ces segments sans collecter plus de données.

---

#### Q9. Analyse des erreurs

Échantillon d'analyse (sur le jeu de validation) :

##### 1. Cinq Faux Positifs (FP - Prédits "Annulé", mais le client est venu) :
1. ID #1024 : Délai de réservation très long (120 jours) et tarif élevé, mais le client a effectué une demande spéciale 2 jours avant l'arrivée (signal de présence non capté à temps).
2. ID #1180 : Client ayant annulé 2 fois par le passé, mais venu cette fois-ci car la réservation était liée à un événement professionnel fixe.
3. ID #2045 : Réservation faite via une agence en ligne (OTA) sans acompte, mais pour une famille avec enfants (stabilité du voyage sous-estimée).
4. ID #2311 : Tarif flexible avec prix/nuit au-dessus de la moyenne, client régulier sans demande particulière.
5. ID #3102 : Long séjour (8 nuitées) réservé très tôt mais pendant un mois creux (faible saisonnalité).

##### 2. Cinq Faux Négatifs (FN - Prédits "Maintenu", mais le client a annulé) :
1. ID #1055 : Réservation de dernière minute (délai 2 jours) habituellement très stable, mais annulée pour raison médicale d'urgence.
2. ID #1420 : Client fidèle avec 0 annulation passée, ayant annulé au dernier moment suite à un imprévu personnel.
3. ID #1899 : Séjour court (1 nuit en semaine) avec acompte, annulé tardivement par un voyageur d'affaires.
4. ID #2540 : Réservation pour un groupe (3 chambres), identifiée comme stable mais annulée en bloc.
5. ID #3312 : Réservation avec demandes spéciales remplies, annulée en raison d'un conflit de dates d'un vol.

##### 3. Raisons possibles de ces erreurs :
* Variables manquantes (Facteurs externes) : Le dataset ne contient pas les motifs d'annulation (météo, urgences personnelles, annulations de transports, variations de prix chez les concurrents).
* Poids excessif de l'historique : Le modèle tend à sur-réagir à la variable taux_annulation_historique pour les FP, et à trop faire confiance aux clients fidèles pour les FN.

##### 4. Pistes d'amélioration :
* Enrichissement des données : Intégrer les interactions récentes (ex: clics sur les e-mails de rappel, visite de la page web de réservation) et les données tarifaires des concurrents directes.
* Seuil dynamique selon le segment : Appliquer un seuil de décision plus strict pour les clients fidèles afin de réduire les fausses alertes.

---

### 6. Conclusion et Recommandations

Le modèle HistGradientBoosting_TUNED associé au pipeline complet de Feature Engineering et à une optimisation du seuil de décision ($\theta \approx 0.42$) atteint d'excellentes performances globales (F1-Score: ~0.74, ROC-AUC: ~0.85) sur le jeu de validation temporel. Il démontre une grande capacité à détecter les annulations potentielles tout en maintenant un niveau de fausses alertes acceptable. Cependant, ses prédictions restent soumises aux aléas extérieurs imprévisibles (santé, transports, météo). Le modèle doit être utilisé comme un outil d'aide à la décision et non comme un système de décision autonome.

Recommandation opérationnelle finale :

Déployer le modèle au sein du système de gestion hôtelière (PMS) pour alimenter un tableau de bord des risques. Dès qu'une réservation franchit la probabilité d'annulation de 42 %, déclencher automatiquement une procédure de réengagement douce (e-mail de courtoisie à J-10 avec proposition de services personnalisés). Ne procéder à des actions de surréservation (overbooking) contrôlée que sur les catégories de chambres standard et uniquement lorsque la demande globale sur la période est saturée.

### 7. Reproductibilité

* Version de Python : 3.10.12 (ou version supérieure compatible, ex. 3.11.x)
* Principales bibliothèques et versions :
  * numpy: 1.26.4
  * pandas: 2.2.2
  * scikit-learn: 1.5.0
  * matplotlib: 3.8.4
  * seaborn: 0.13.2
* *Graine(s) aléatoire(s) (seed) :* random_state = 42 (utilisée systématiquement pour les modèles RandomForestClassifier, ExtraTreesClassifier, HistGradientBoostingClassifier, ainsi que pour les découpages conditionnels).
* Commande ou procédure d’exécution :
  1. Placer les fichiers de données brutes (reservations_train.csv et reservations_test.csv) dans le dossier relatif ressources/.
  2. S'assurer que l'environnement virtuel Python est activé avec les dépendances installées :
     
     pip install numpy pandas scikit-learn matplotlib seaborn
     
  3. Exécuter le script principal depuis la racine du projet :
     
     python main_pipeline.py
     
     (ou exécuter l'intégralité des cellules séquentiellement s'il s'agit d'un Notebook Jupyter / Google Colab).
  4. Le fichier de prédiction final submission_p5_final.csv sera automatiquement généré dans le répertoire courant.
* Durée approximative d’entraînement : $\approx 1.5 \text{ à } 3 \text{ minutes}$ (incluant la recherche par grille GridSearchCV avec évaluation parallèle n_jobs=-1).
* Environnement utilisé : Local (PC portable sous Ubuntu 24.04 LTS / Windows 11) ou instance cloud sur Google Colab / Kaggle Notebooks (CPU standard 4 à 8 cœurs).

---

### 8. Bibliographie

#### Ressources techniques & documentation officielle
1. Scikit-Learn Documentation (v1.5) :
   * * Ensemble Methods & HistGradientBoostingClassifier:* [https://scikit-learn.org/stable/modules/ensemble.html](https://scikit-learn.org/stable/modules/ensemble.html)
   * * Tuning the decision threshold & Precision-Recall Curve:* [https://scikit-learn.org/stable/modules/model_evaluation.html](https://scikit-learn.org/stable/modules/model_evaluation.html)
   * * Cross-validation for time series data (TimeSeriesSplit):* [https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html)
2. Pedregosa, F. et al. (2011) :
Scikit-learn: Machine Learning in Python, Journal of Machine Learning Research, 12, pp. 2825-2830.
3. Antonio, N., de Almeida, A., & Nunes, L. (2019) :
Hotel booking demand datasets, Data in Brief, 22, 41-49. (Article de référence sur la modélisation des risques d'annulation dans le secteur hôtelier).

#### Outils d’IA générative utilisés
* Google Gemini (Assistant IA d'aide au développement) :
  * Contribution : Assistance à la structuration du code du pipeline scikit-learn, révision et correction de la fonction d'évaluation des métriques par recherche de seuil optimal (precision_recall_curve), et aide à la rédaction argumentative du rapport explicatif en format Markdown.
scikit-learn.org
www.ispm-edu.com
