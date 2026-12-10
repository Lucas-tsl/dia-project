import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import numpy as np
import os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'charts')

# ============================================================
# 1. GANTT — Largeur canvas augmentée, marges généreuses
# ============================================================
fig, ax = plt.subplots(figsize=(18, 7))
fig.patch.set_facecolor('#F4F6FA')
ax.set_facecolor('#F4F6FA')

phases = [
    ("Phase 1 — Cadrage & Ingénierie des Données", "2025-10-01", "2026-01-15", "#5B3BB0"),
    ("Phase 2 — EDA & Préparation des Données",     "2026-01-15","2026-03-15", "#8B5AAF"),
    ("Phase 3 — Modélisation ML (MVP XGBoost)",     "2026-03-01","2026-05-01", "#3A9FBF"),
    ("Phase 4 — Dataviz & Tableau de Bord",         "2026-04-15","2026-05-20", "#2ABFAF"),
    ("Phase 5 — Finalisation & Soutenance",          "2026-05-15","2026-06-15", "#2DAF6A"),
]

import datetime
def to_num(d):
    dt = datetime.datetime.strptime(d, "%Y-%m-%d")
    return (dt - datetime.datetime(2025,10,1)).days

y_pos = list(range(len(phases)-1, -1, -1))
for i, (label, start, end, color) in enumerate(phases):
    s = to_num(start)
    e = to_num(end)
    ax.barh(y_pos[i], e - s, left=s, height=0.5, color=color, alpha=0.88, edgecolor='white', linewidth=1.5)

# Axe X = dates
total_days = to_num("2026-06-15")
months = []
d = datetime.datetime(2025,10,1)
end_d = datetime.datetime(2026,7,1)
while d < end_d:
    months.append(d)
    if d.month == 12:
        d = d.replace(year=d.year+1, month=1)
    else:
        d = d.replace(month=d.month+1)

tick_positions = [(m - datetime.datetime(2025,10,1)).days for m in months]
tick_labels = [m.strftime("%b %Y") for m in months]
ax.set_xticks(tick_positions)
ax.set_xticklabels(tick_labels, fontsize=11, rotation=30, ha='right', fontweight='bold')
ax.set_xlim(-5, total_days + 5)

# Axe Y — labels des phases
ax.set_yticks(y_pos)
ax.set_yticklabels([p[0] for p in phases], fontsize=12, fontweight='bold', color='#1A1A2E')
ax.set_ylim(-0.6, len(phases) - 0.4)

# Grille
for tp in tick_positions:
    ax.axvline(tp, color='#C8CCE0', linewidth=0.8, linestyle='--', zorder=0)

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(False)
ax.tick_params(left=False)

ax.set_title("Rétroplanning Gantt — Projet IA Groupe Novi (Oct. 2025 – Juin 2026)",
             fontsize=16, fontweight='bold', color='#1A1A2E', pad=18)

plt.tight_layout(pad=1.5)
# Marges gauche généreuses pour les labels
plt.subplots_adjust(left=0.30, right=0.97, top=0.90, bottom=0.18)

plt.savefig(os.path.join(OUT, 'chart_gantt.png'),
            dpi=150, bbox_inches='tight', facecolor='#F4F6FA')
plt.close()
print("Gantt OK")
