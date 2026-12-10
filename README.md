# Prédiction de l'abandon de panier · Groupe NOVI

**Mastère 1 Data & IA, Nexa Digital School, 2025–2026.** Projet mené en alternance au Groupe NOVI
(boutiques WooCommerce bien-être et beauté). Auteur : Lucas Troteseil.

> 🇬🇧 *Cart abandonment prediction for WooCommerce stores (Master's project). End-to-end pipeline on a
> simulated dataset: generation, EDA, XGBoost vs. baselines, dashboard. The data are synthetic, so the
> score validates the pipeline, not real-world performance.*

## Problématique

Comment prédire l'abandon de panier pendant la session, pour déclencher une action de rétention ciblée
(relance, aide au paiement, code promo), à partir des données de comportement et de performance web des
sessions WooCommerce ?

## Ce que contient le projet

- Un **cadrage métier** : cahier des charges, variables candidates, budget et rétroplanning
  (`4DIA_PROJET_BDX.pdf`, mémoire `DIA_COMPLET.docx`, soutenance `PREZ_NOVI_IA.pptx`).
- Un **pipeline reproductible** (`src/generate_all.py`) : génération du jeu de données, analyse
  exploratoire, entraînement XGBoost, évaluation, graphiques et tableau de bord.

## Données : simulées, et c'est important pour lire les résultats

Le jeu de données `data/sessions_novi_dataset.csv` n'est pas issu des boutiques : il est **généré par
le script** (1 000 sessions, 8 variables).

La génération tire d'abord l'étiquette (`is_abandoned`, environ 70 % d'abandons), puis chaque variable
selon une loi différente pour les abandons et les conversions (chargement plus lent, plus d'erreurs
JavaScript, passage en caisse plus long…). Le lien entre variables et abandon vient donc de mes
hypothèses métier, pas de l'observation.

| Variable | Type | Description |
|---|---|---|
| `session_id` | texte | identifiant pseudonymisé |
| `device_type` | catégorie | mobile / desktop / tablet |
| `page_load_avg` | réel | temps de chargement moyen (s) |
| `checkout_time` | réel | durée du passage en caisse (s) |
| `js_error_count` | entier | nombre d'erreurs JavaScript |
| `cart_value` | réel | valeur du panier (€) |
| `cart_item_count` | entier | nombre d'articles |
| `pages_visited` | entier | pages visitées pendant la session |
| `is_abandoned` | 0/1 | **variable cible** |

## Résultats et comment les lire

Découpage 70 / 30 stratifié, graine fixée (résultats identiques à chaque exécution).

| Modèle | F1 |
|---|---|
| Toujours prédire « abandon » (classe majoritaire) | 0,82 |
| Régression logistique | 0,93 |
| **XGBoost** (100 arbres, profondeur 5) | **0,92** (accuracy 0,89, précision 0,92, rappel 0,93) |

Un modèle linéaire fait aussi bien que XGBoost, et la classe majoritaire atteint déjà 0,82. Les classes
sont construites séparées, donc le score **valide le pipeline** (préparation, entraînement, évaluation,
restitution). Il **ne mesure pas** ce que le modèle ferait sur de vraies sessions.

| Variables les plus influentes | Matrice de confusion |
|---|---|
| ![Importance des variables](charts/chart_feature_importance.png) | ![Matrice de confusion](charts/chart_confusion_matrix.png) |

![Tableau de bord](charts/chart_dashboard.png)

## Passer à des données réelles

1. Collecter les sessions : événements panier et caisse côté WooCommerce, temps de chargement et erreurs
   JavaScript via GA4 ou un script de mesure réelle des utilisateurs (RUM), avec consentement.
2. Définir l'abandon sans ambiguïté (panier créé, pas de commande sous 24 h) et dater chaque variable pour
   n'utiliser que ce qui est connu **pendant** la session (pas de fuite de données).
3. Évaluer sur une période postérieure à l'entraînement, comparer aux mêmes repères (classe majoritaire,
   régression logistique), puis mesurer l'effet des relances par un test A/B plutôt que par le F1.

## Reproduire

```bash
pip install -r requirements.txt
python src/generate_all.py      # → data/sessions_novi_dataset.csv, charts/*.png, scores dans la console
python src/regenerate_images.py # rétroplanning (Gantt) en grand format
node src/create_pptx.js         # diaporama (npm install pptxgenjs)
```

## Structure

```
src/generate_all.py        génération des données, EDA, XGBoost, repères, graphiques
src/regenerate_images.py   rétroplanning en grand format
src/create_pptx.js         diaporama de soutenance (pptxgenjs)
data/                      jeu de données simulé (1 000 sessions)
charts/                    graphiques du mémoire et du tableau de bord
DIA_COMPLET.docx           mémoire professionnel
PREZ_NOVI_IA.pptx          soutenance (14 diapositives, notes)
4DIA_PROJET_BDX.pdf        cahier des charges
```

Le mémoire (`DIA_COMPLET.docx`), remis tel quel, contient deux illustrations simulées (une table façon
DBeaver et un extrait de code façon VS Code, dessinées avec Matplotlib). Je les ai retirées du dépôt, avec leur script de génération,
pour ne garder que des graphiques issus des données.

## Stack

Python · pandas · NumPy · scikit-learn · XGBoost · Matplotlib · seaborn · Node.js (pptxgenjs).
Contexte métier : WooCommerce, Google Analytics, Brevo.
