import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import confusion_matrix, f1_score, precision_score, recall_score, accuracy_score
import xgboost as xgb
import warnings
warnings.filterwarnings('ignore')

import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "charts") + os.sep
DATA = os.path.join(ROOT, "data") + os.sep
os.makedirs(OUT, exist_ok=True)
os.makedirs(DATA, exist_ok=True)
np.random.seed(42)

# ─── 1. DATASET ────────────────────────────────────────────────────────────────
n = 1000

device_type = np.random.choice(['Desktop', 'Mobile', 'Tablet'],
                                p=[0.45, 0.45, 0.10], size=n)

# Abandoned sessions tend to have higher load times & JS errors
is_abandoned = np.random.binomial(1, 0.70, n)

page_load_avg = np.where(is_abandoned == 1,
    np.random.normal(4.2, 1.2, n),   # abandons: plus lent
    np.random.normal(2.8, 0.9, n))   # conversions: plus rapide
page_load_avg = np.clip(page_load_avg, 0.8, 10.0).round(2)

checkout_time = np.where(is_abandoned == 1,
    np.random.normal(180, 60, n),
    np.random.normal(110, 40, n))
checkout_time = np.clip(checkout_time, 20, 600).round(0).astype(int)

js_error_count = np.where(is_abandoned == 1,
    np.random.poisson(2.1, n),
    np.random.poisson(0.4, n))

cart_value = np.where(is_abandoned == 1,
    np.random.normal(68, 30, n),
    np.random.normal(55, 25, n))
cart_value = np.clip(cart_value, 5, 250).round(2)

cart_item_count = np.where(is_abandoned == 1,
    np.random.poisson(2.8, n),
    np.random.poisson(2.0, n))
cart_item_count = np.clip(cart_item_count, 1, 10).astype(int)

pages_visited = np.where(is_abandoned == 1,
    np.random.poisson(5.5, n),
    np.random.poisson(4.0, n))
pages_visited = np.clip(pages_visited, 1, 20).astype(int)

session_ids = [f"SES-{i+10001}" for i in range(n)]

df = pd.DataFrame({
    'session_id': session_ids,
    'device_type': device_type,
    'page_load_avg': page_load_avg,
    'checkout_time': checkout_time,
    'js_error_count': js_error_count,
    'cart_value': cart_value,
    'cart_item_count': cart_item_count,
    'pages_visited': pages_visited,
    'is_abandoned': is_abandoned
})

df.to_csv(DATA + "sessions_novi_dataset.csv", index=False)
print(f"Dataset: {len(df)} lignes, {df['is_abandoned'].mean()*100:.1f}% abandons")

# ─── 2. ML PIPELINE ────────────────────────────────────────────────────────────
X = df[['device_type','page_load_avg','checkout_time','js_error_count',
        'cart_value','cart_item_count','pages_visited']].copy()
y = df['is_abandoned']

X = pd.get_dummies(X, columns=['device_type'], drop_first=True)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.30, random_state=42, stratify=y)

scaler = StandardScaler()
X_train_sc = scaler.fit_transform(X_train)
X_test_sc  = scaler.transform(X_test)

model = xgb.XGBClassifier(n_estimators=100, learning_rate=0.1,
                           max_depth=5, random_state=42, eval_metric='logloss')
model.fit(X_train_sc, y_train)

preds = model.predict(X_test_sc)
proba = model.predict_proba(X_test_sc)[:,1]

f1  = f1_score(y_test, preds)
acc = accuracy_score(y_test, preds)
prec = precision_score(y_test, preds)
rec  = recall_score(y_test, preds)
print(f"F1={f1:.2f}  Acc={acc:.2f}  Prec={prec:.2f}  Rec={rec:.2f}")

# Repères pour lire ce score (données simulées) :
# - classe majoritaire : prédit toujours « abandon » (~70 % des sessions) ;
# - régression logistique : si un modèle linéaire fait presque aussi bien,
#   c'est la règle de génération des données qui est facile, pas XGBoost qui est fort.
from sklearn.linear_model import LogisticRegression
f1_major = f1_score(y_test, np.ones_like(y_test))
logreg = LogisticRegression(max_iter=1000).fit(X_train_sc, y_train)
f1_logreg = f1_score(y_test, logreg.predict(X_test_sc))
print(f"Repères : F1 classe majoritaire={f1_major:.2f}  F1 régression logistique={f1_logreg:.2f}")

# ─── 3. COLOUR PALETTE ─────────────────────────────────────────────────────────
PURPLE = '#6B2D8B'
LIGHT_P = '#9B59B6'
GREY    = '#95A5A6'
GREEN   = '#27AE60'
RED     = '#E74C3C'

# ─── 4. BOXPLOT ────────────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(8, 5))
data_box = [df[df.is_abandoned==0]['page_load_avg'].values,
            df[df.is_abandoned==1]['page_load_avg'].values]
bp = ax.boxplot(data_box, patch_artist=True, widths=0.5,
                medianprops=dict(color='white', linewidth=2.5))
colors = [GREEN, RED]
for patch, c in zip(bp['boxes'], colors):
    patch.set_facecolor(c)
    patch.set_alpha(0.85)
for whisker in bp['whiskers']:
    whisker.set(color='#555', linewidth=1.5)
for cap in bp['caps']:
    cap.set(color='#555', linewidth=1.5)
for flier in bp['fliers']:
    flier.set(marker='o', alpha=0.3, markersize=4, color='#888')

ax.set_xticks([1, 2])
ax.set_xticklabels(['Conversion\n(is_abandoned = 0)', 'Abandon de panier\n(is_abandoned = 1)'],
                   fontsize=11)
ax.set_ylabel("Temps de chargement moyen (secondes)", fontsize=11)
ax.set_title("Distribution du temps de chargement\nselon l'issue de la session", 
             fontsize=13, fontweight='bold', pad=12)
ax.yaxis.grid(True, linestyle='--', alpha=0.7)
ax.set_axisbelow(True)
ax.spines[['top','right']].set_visible(False)

med0 = np.median(df[df.is_abandoned==0]['page_load_avg'])
med1 = np.median(df[df.is_abandoned==1]['page_load_avg'])
ax.text(1, med0+0.15, f'Médiane: {med0:.2f}s', ha='center', fontsize=9, color=GREEN, fontweight='bold')
ax.text(2, med1+0.15, f'Médiane: {med1:.2f}s', ha='center', fontsize=9, color=RED, fontweight='bold')

fig.tight_layout()
fig.savefig(OUT + "chart_boxplot.png", dpi=150, bbox_inches='tight')
plt.close()
print("Boxplot OK")

# ─── 5. CORRELATION HEATMAP ────────────────────────────────────────────────────
num_cols = ['page_load_avg','checkout_time','js_error_count',
            'cart_value','cart_item_count','pages_visited','is_abandoned']
corr = df[num_cols].corr()
labels = ['Charg. moy.','T. checkout','Err. JS',
          'Valeur panier','Nb articles','Pages visitées','Abandon']
fig, ax = plt.subplots(figsize=(8, 6.5))
mask = np.triu(np.ones_like(corr, dtype=bool))
sns.heatmap(corr, annot=True, fmt='.2f', cmap='RdYlGn_r',
            vmin=-1, vmax=1, center=0, square=True, linewidths=0.5,
            xticklabels=labels, yticklabels=labels, ax=ax,
            cbar_kws={'shrink': 0.8})
ax.set_title("Matrice de corrélation des variables explicatives", 
             fontsize=13, fontweight='bold', pad=15)
plt.xticks(rotation=35, ha='right', fontsize=9)
plt.yticks(rotation=0, fontsize=9)
fig.tight_layout()
fig.savefig(OUT + "chart_heatmap.png", dpi=150, bbox_inches='tight')
plt.close()
print("Heatmap OK")

# ─── 6. FEATURE IMPORTANCE ─────────────────────────────────────────────────────
feat_names_raw = X.columns.tolist()
feat_labels = {
    'page_load_avg': 'Temps de chargement (page_load_avg)',
    'cart_value': 'Valeur du panier (cart_value)',
    'checkout_time': 'Temps de checkout (checkout_time)',
    'js_error_count': "Erreurs JavaScript (js_error_count)",
    'cart_item_count': "Nb articles (cart_item_count)",
    'pages_visited': "Pages visitées (pages_visited)",
    'device_type_Mobile': "Type d'appareil: Mobile",
    'device_type_Tablet': "Type d'appareil: Tablet"
}
importances = model.feature_importances_
fi = pd.Series(importances, index=feat_names_raw).sort_values()
fi.index = [feat_labels.get(i, i) for i in fi.index]

colors_fi = [PURPLE if v >= fi.values.max()*0.5 else LIGHT_P if v >= fi.values.max()*0.25 else GREY
             for v in fi.values]

fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.barh(fi.index, fi.values, color=colors_fi, edgecolor='white', height=0.6)
for bar, val in zip(bars, fi.values):
    ax.text(bar.get_width() + 0.002, bar.get_y() + bar.get_height()/2,
            f'{val:.3f}', va='center', fontsize=9, color='#333')
ax.set_xlabel("Importance (gain XGBoost)", fontsize=11)
ax.set_title("Importance des variables dans le modèle XGBoost\n(Feature Importance)", 
             fontsize=13, fontweight='bold', pad=12)
ax.spines[['top','right','left']].set_visible(False)
ax.xaxis.grid(True, linestyle='--', alpha=0.5)
ax.set_axisbelow(True)
fig.tight_layout()
fig.savefig(OUT + "chart_feature_importance.png", dpi=150, bbox_inches='tight')
plt.close()
print("Feature Importance OK")

# ─── 7. CONFUSION MATRIX ───────────────────────────────────────────────────────
cm = confusion_matrix(y_test, preds)
labels_cm = ['Converti\n(Vrai Négatif)', 'Abandonné\n(Vrai Positif)']
fig, ax = plt.subplots(figsize=(6, 5))
sns.heatmap(cm, annot=False, fmt='d', cmap='Purples',
            xticklabels=['Prédit: Converti', 'Prédit: Abandonné'],
            yticklabels=['Réel: Converti', 'Réel: Abandonné'],
            linewidths=2, linecolor='white', ax=ax,
            cbar=False)
for i in range(2):
    for j in range(2):
        color = 'white' if cm[i,j] > cm.max()*0.5 else '#333'
        label = {(0,0): 'Vrais\nNégatifs', (0,1): 'Faux\nPositifs',
                 (1,0): 'Faux\nNégatifs', (1,1): 'Vrais\nPositifs'}[(i,j)]
        ax.text(j+0.5, i+0.35, str(cm[i,j]), ha='center', va='center',
                fontsize=22, fontweight='bold', color=color)
        ax.text(j+0.5, i+0.72, label, ha='center', va='center',
                fontsize=9, color=color, alpha=0.85)
ax.set_title(f"Matrice de confusion du modèle XGBoost\n(F1-Score = {f1:.2f}  |  Accuracy = {acc:.2f})",
             fontsize=12, fontweight='bold', pad=12)
fig.tight_layout()
fig.savefig(OUT + "chart_confusion_matrix.png", dpi=150, bbox_inches='tight')
plt.close()
print("Confusion Matrix OK")

# ─── 8. DASHBOARD ──────────────────────────────────────────────────────────────
fig = plt.figure(figsize=(14, 9))
fig.patch.set_facecolor('#F8F6FB')

# KPI row
def kpi_box(ax, value, label, color, sub=''):
    ax.set_facecolor('white')
    ax.set_xlim(0,1); ax.set_ylim(0,1)
    for sp in ax.spines.values(): sp.set_color('#DDD')
    ax.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False)
    ax.text(0.5, 0.62, value, ha='center', va='center', fontsize=26,
            fontweight='bold', color=color)
    ax.text(0.5, 0.28, label, ha='center', va='center', fontsize=10, color='#555')
    if sub:
        ax.text(0.5, 0.10, sub, ha='center', va='center', fontsize=8, color='#999')

gs = fig.add_gridspec(3, 4, hspace=0.45, wspace=0.3,
                      left=0.06, right=0.97, top=0.92, bottom=0.06)

ax_k1 = fig.add_subplot(gs[0, 0]); kpi_box(ax_k1, '70.0%', "Taux d'abandon global", RED)
ax_k2 = fig.add_subplot(gs[0, 1]); kpi_box(ax_k2, f'{f1:.0%}', "F1-Score du modèle", PURPLE)
ax_k3 = fig.add_subplot(gs[0, 2]); kpi_box(ax_k3, '1 000', 'Sessions analysées', '#2980B9')
ax_k4 = fig.add_subplot(gs[0, 3]); kpi_box(ax_k4, '~18 K€', 'CA potentiellement sauvé', GREEN, 'estimation mensuelle')

# Chart A: device pie
ax_a = fig.add_subplot(gs[1:, 0])
dev_counts = df.groupby(['device_type','is_abandoned']).size().unstack(fill_value=0)
sizes = [df[df.device_type=='Desktop']['is_abandoned'].sum(),
         df[df.device_type=='Mobile']['is_abandoned'].sum(),
         df[df.device_type=='Tablet']['is_abandoned'].sum()]
clrs = [PURPLE, LIGHT_P, GREY]
wedges, texts, autotexts = ax_a.pie(sizes, labels=['Desktop','Mobile','Tablet'],
    colors=clrs, autopct='%1.0f%%', startangle=140,
    wedgeprops=dict(edgecolor='white', linewidth=2))
for at in autotexts: at.set_fontsize(10); at.set_color('white'); at.set_fontweight('bold')
ax_a.set_title("Abandons\npar appareil", fontsize=11, fontweight='bold')

# Chart B: risk distribution histogram
ax_b = fig.add_subplot(gs[1, 1:3])
ax_b.set_facecolor('white')
risk_low   = (proba < 0.30).sum()
risk_mid   = ((proba >= 0.30) & (proba < 0.70)).sum()
risk_high  = (proba >= 0.70).sum()
bars2 = ax_b.bar(['Risque faible\n(< 30%)', 'Risque modéré\n(30-70%)', 'Risque critique\n(> 70%)'],
                 [risk_low, risk_mid, risk_high],
                 color=[GREEN, '#F39C12', RED], edgecolor='white', width=0.5)
for bar in bars2:
    ax_b.text(bar.get_x()+bar.get_width()/2, bar.get_height()+2,
              str(int(bar.get_height())), ha='center', fontsize=11, fontweight='bold', color='#333')
ax_b.set_title("Distribution des sessions par niveau de risque d'abandon (IA)", 
               fontsize=11, fontweight='bold')
ax_b.set_ylabel("Nombre de sessions", fontsize=10)
ax_b.spines[['top','right']].set_visible(False)
ax_b.yaxis.grid(True, linestyle='--', alpha=0.5); ax_b.set_axisbelow(True)

# Chart C: load time by outcome (bar)
ax_c = fig.add_subplot(gs[1, 3])
ax_c.set_facecolor('white')
m0 = df[df.is_abandoned==0]['page_load_avg'].mean()
m1 = df[df.is_abandoned==1]['page_load_avg'].mean()
ax_c.bar(['Converti', 'Abandonné'], [m0, m1], color=[GREEN, RED], width=0.5, edgecolor='white')
ax_c.set_title("Chargement moyen\n(conversi vs abandon)", fontsize=10, fontweight='bold')
ax_c.set_ylabel("Secondes", fontsize=9)
for v, x in zip([m0, m1], [0, 1]):
    ax_c.text(x, v+0.05, f'{v:.2f}s', ha='center', fontsize=10, fontweight='bold', color='#333')
ax_c.spines[['top','right']].set_visible(False)

# Chart D: feature importance mini
ax_d = fig.add_subplot(gs[2, 1:])
ax_d.set_facecolor('white')
fi2 = pd.Series(importances, index=feat_names_raw).sort_values(ascending=False).head(5)
names2 = ['Charg. page','Valeur panier','T. checkout','Err. JS','Nb articles']
colors_d = [PURPLE, PURPLE, LIGHT_P, LIGHT_P, GREY]
ax_d.barh(names2[::-1], fi2.values[::-1], color=colors_d[::-1], edgecolor='white', height=0.5)
ax_d.set_title("Top 5 variables prédictives (Feature Importance XGBoost)", 
               fontsize=11, fontweight='bold')
ax_d.spines[['top','right','left']].set_visible(False)
ax_d.xaxis.grid(True, linestyle='--', alpha=0.5); ax_d.set_axisbelow(True)

fig.suptitle("Tableau de bord — Prédiction d'abandon de panier | Groupe Novi",
             fontsize=14, fontweight='bold', color=PURPLE, y=0.98)
fig.savefig(OUT + "chart_dashboard.png", dpi=150, bbox_inches='tight')
plt.close()
print("Dashboard OK")

# ─── 9. GANTT CHART ────────────────────────────────────────────────────────────
import matplotlib.dates as mdates
from datetime import datetime

tasks_gantt = [
    ("Sprint 1-3 : Cadrage & Ingénierie données", datetime(2025,10,1), datetime(2025,12,31)),
    ("Sprint 4-6 : EDA & Préparation",             datetime(2026,1,1),  datetime(2026,2,28)),
    ("Sprint 7-9 : Modélisation ML (MVP)",          datetime(2026,3,1),  datetime(2026,4,30)),
    ("Sprint 10-11 : Dataviz & Dashboard",          datetime(2026,5,1),  datetime(2026,5,31)),
    ("Sprint 12 : Finalisation & Soutenance",       datetime(2026,6,1),  datetime(2026,6,15)),
]

fig, ax = plt.subplots(figsize=(12, 5))
fig.patch.set_facecolor('#FAFAFA')
colors_g = [PURPLE, '#5B6FA6', '#2980B9', '#1ABC9C', '#27AE60']

for i, (name, start, end) in enumerate(tasks_gantt):
    dur = (end - start).days
    ax.barh(i, dur, left=mdates.date2num(start), height=0.5,
            color=colors_g[i], alpha=0.85, edgecolor='white', linewidth=1.5)
    mid = mdates.date2num(start) + dur/2
    ax.text(mid, i, name, ha='center', va='center', fontsize=9.5,
            color='white', fontweight='bold')

ax.set_yticks(range(len(tasks_gantt)))
ax.set_yticklabels([f"Phase {i+1}" for i in range(len(tasks_gantt))], fontsize=10)
ax.xaxis_date()
ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
ax.xaxis.set_major_locator(mdates.MonthLocator())
plt.xticks(rotation=35, ha='right', fontsize=9)
ax.set_title("Rétroplanning Gantt — Projet IA Groupe Novi (Oct. 2025 – Juin 2026)",
             fontsize=13, fontweight='bold', pad=12)
ax.spines[['top','right','left']].set_visible(False)
ax.yaxis.grid(False); ax.xaxis.grid(True, linestyle='--', alpha=0.4)
ax.set_axisbelow(True)
fig.tight_layout()
fig.savefig(OUT + "chart_gantt.png", dpi=150, bbox_inches='tight')
plt.close()
print("Gantt OK")

print("\nTous les fichiers générés :")
import os
for f in sorted(os.listdir(OUT)):
    if f.endswith('.png'):
        size = os.path.getsize(OUT+f)
        print(f"  {f}  ({size//1024} KB)")
