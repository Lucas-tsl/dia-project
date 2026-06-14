# Projet IA — Prédiction Abandon Panier · Groupe Novi

**Mastère 1 Data & IA — Nexa Digital School · 2025–2026**  
Auteur : Lucas Troteseil · Alternance Groupe Novi

---

## Problématique

Comment prédire en temps réel l'abandon de panier e-commerce afin de déclencher des actions de rétention ciblées, en exploitant les données comportementales et de performance web des sessions WooCommerce ?

## Approche technique

- **Algorithme** : XGBoost (classification binaire `is_abandoned`)
- **Dataset** : 1 000 sessions fictives (8 variables comportementales)
- **Split** : 70% Train / 30% Test, stratifié
- **Métrique principale** : F1-Score = **0.92**

## Structure du projet

```
├── src/
│   ├── generate_all.py          # Génération dataset + tous les graphiques
│   ├── regenerate_images.py     # Correction/regénération des images
│   ├── generate_screenshots.py  # Screenshots DBeaver & VS Code
│   └── create_pptx.js           # Génération du diaporama (pptxgenjs)
├── data/
│   └── sessions_novi_dataset.csv  # Dataset 1000 sessions
├── charts/
│   ├── chart_gantt.png
│   ├── chart_db_screenshot.png
│   ├── chart_code_screenshot.png
│   ├── chart_boxplot.png
│   ├── chart_heatmap.png
│   ├── chart_feature_importance.png
│   ├── chart_confusion_matrix.png
│   └── chart_dashboard.png
├── docs/
├── DIA_COMPLET.docx             # Mémoire professionnel complet
├── PREZ_NOVI_IA.pptx            # Diaporama soutenance (14 slides)
└── 4DIA_PROJET_BDX.pdf          # Cahier des charges
```

## Variables du dataset

| Variable | Type | Description |
|---|---|---|
| `session_id` | string | Identifiant pseudonymisé |
| `device_type` | catégorie | mobile / desktop / tablet |
| `page_load_avg` | float | Temps de chargement moyen (s) |
| `checkout_time` | float | Durée passage en caisse (s) |
| `js_error_count` | int | Nombre d'erreurs JavaScript |
| `cart_value` | float | Valeur du panier (€) |
| `cart_item_count` | int | Nombre d'articles |
| `pages_visited` | int | Pages visitées par session |
| `is_abandoned` | 0/1 | **Variable cible** |

## Résultats du modèle

| Métrique | Score |
|---|---|
| F1-Score | **0.92** |
| Accuracy | 0.89 |
| Précision | 0.92 |
| Rappel | 0.93 |

## Livrables remis

- `DIA_COMPLET.docx` — Mémoire professionnel (9 images, sommaire, budget)
- `PREZ_NOVI_IA.pptx` — Présentation soutenance (14 slides, notes présentateur)
- `data/sessions_novi_dataset.csv` — Dataset fictif 1000 sessions

## Stack technique

Python · pandas · numpy · scikit-learn · XGBoost · matplotlib · seaborn · Node.js · pptxgenjs · MySQL (WooCommerce) · Brevo CRM · Google Analytics
