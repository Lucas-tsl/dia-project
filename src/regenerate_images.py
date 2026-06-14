import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import numpy as np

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

plt.savefig('/sessions/upbeat-sweet-faraday/mnt/outputs/chart_gantt.png',
            dpi=150, bbox_inches='tight', facecolor='#F4F6FA')
plt.close()
print("Gantt OK")


# ============================================================
# 2. DB SCREENSHOT — Tableau clair style DBeaver (fond blanc)
# ============================================================
fig, ax = plt.subplots(figsize=(18, 9))
fig.patch.set_facecolor('#2B2B2B')
ax.set_facecolor('#2B2B2B')
ax.axis('off')

# Barre titre DBeaver
title_bar = FancyBboxPatch((0, 0.92), 1, 0.08, transform=ax.transAxes,
    boxstyle="square,pad=0", facecolor='#3C3F41', edgecolor='none', clip_on=False)
ax.add_patch(title_bar)
ax.text(0.02, 0.955, '●  ●  ●', transform=ax.transAxes,
        fontsize=13, color='#888', ha='left', va='center', fontfamily='monospace')
ax.text(0.5, 0.955, 'DBeaver — sessions_novi @ localhost:3306',
        transform=ax.transAxes, fontsize=12, color='#BBBBBB',
        ha='center', va='center', fontweight='bold')

# Toolbar SQL
ax.add_patch(FancyBboxPatch((0, 0.83), 1, 0.09, transform=ax.transAxes,
    boxstyle="square,pad=0", facecolor='#313335', edgecolor='none', clip_on=False))
ax.text(0.02, 0.875, 'SELECT * FROM sessions_novi LIMIT 10;',
        transform=ax.transAxes, fontsize=11, color='#A9B7C6',
        ha='left', va='center', fontfamily='monospace')
ax.text(0.88, 0.875, '▶ Exécuter',
        transform=ax.transAxes, fontsize=10, color='#6A9955',
        ha='left', va='center', fontweight='bold')

# Tableau
cols = ['session_id','device_type','page_load_avg','checkout_time','js_errors','cart_value','cart_items','pages_visited','is_abandoned']
data = [
    ['SN-1001','mobile',  '5.21','38.4','2','142.50','3','7','1'],
    ['SN-1002','desktop', '2.90','15.8','0','89.99', '1','4','0'],
    ['SN-1003','tablet',  '4.76','52.1','1','234.00','5','9','1'],
    ['SN-1004','mobile',  '6.13','61.3','3','67.50', '2','11','1'],
    ['SN-1005','desktop', '1.85','10.2','0','315.00','4','3','0'],
    ['SN-1006','mobile',  '3.44','29.7','1','128.00','2','6','1'],
    ['SN-1007','desktop', '2.10','12.5','0','54.99', '1','5','0'],
    ['SN-1008','tablet',  '5.88','45.9','2','189.90','3','8','1'],
    ['SN-1009','mobile',  '4.22','33.1','1','76.00', '2','7','1'],
    ['SN-1010','desktop', '3.01','18.4','0','420.00','6','5','0'],
]

header_bg = '#3D5A6A'
row_bg1 = '#3C3F41'
row_bg2 = '#313335'
header_fg = '#FFFFFF'
cell_fg = '#D4D4D4'
accent_fg = '#61AFEF'

col_widths = [0.10, 0.10, 0.12, 0.12, 0.10, 0.11, 0.10, 0.13, 0.12]
x_starts = [0]
for w in col_widths[:-1]:
    x_starts.append(x_starts[-1] + w)

row_h = 0.063
header_y = 0.78

# Header
for j, (col, xs, cw) in enumerate(zip(cols, x_starts, col_widths)):
    ax.add_patch(plt.Rectangle((xs, header_y), cw, row_h,
        transform=ax.transAxes, facecolor=header_bg, edgecolor='#555', linewidth=0.5, clip_on=False))
    ax.text(xs + cw/2, header_y + row_h/2, col,
        transform=ax.transAxes, fontsize=9, color=header_fg,
        ha='center', va='center', fontweight='bold', fontfamily='monospace')

# Rows
for i, row in enumerate(data):
    ry = header_y - (i+1)*row_h
    bg = row_bg1 if i % 2 == 0 else row_bg2
    for j, (cell, xs, cw) in enumerate(zip(row, x_starts, col_widths)):
        ax.add_patch(plt.Rectangle((xs, ry), cw, row_h,
            transform=ax.transAxes, facecolor=bg, edgecolor='#444', linewidth=0.3, clip_on=False))
        color = '#E5C07B' if j == 0 else ('#98C379' if cell in ['0','1'] and j==8 else cell_fg)
        if j == 8 and cell == '1':
            color = '#E06C75'
        ax.text(xs + cw/2, ry + row_h/2, cell,
            transform=ax.transAxes, fontsize=9, color=color,
            ha='center', va='center', fontfamily='monospace')

# Barre status bas
ax.add_patch(FancyBboxPatch((0, 0), 1, 0.04, transform=ax.transAxes,
    boxstyle="square,pad=0", facecolor='#3C3F41', edgecolor='none', clip_on=False))
ax.text(0.02, 0.02, '10 lignes retournées  |  sessions_novi  |  MySQL 8.0  |  localhost:3306',
    transform=ax.transAxes, fontsize=9, color='#888',
    ha='left', va='center', fontfamily='monospace')

plt.tight_layout(pad=0)
plt.savefig('/sessions/upbeat-sweet-faraday/mnt/outputs/chart_db_screenshot.png',
            dpi=150, bbox_inches='tight', facecolor='#2B2B2B')
plt.close()
print("DB screenshot OK")


# ============================================================
# 3. CODE SCREENSHOT — .env complet, pas de coupure
# ============================================================
fig, ax = plt.subplots(figsize=(16, 11))
fig.patch.set_facecolor('#1E1E1E')
ax.set_facecolor('#1E1E1E')
ax.axis('off')

# Barre titre VS Code
ax.add_patch(FancyBboxPatch((0, 0.95), 1, 0.05, transform=ax.transAxes,
    boxstyle="square,pad=0", facecolor='#323233', edgecolor='none', clip_on=False))
ax.text(0.5, 0.973, '.env — Projet-IA-Novi — Visual Studio Code',
    transform=ax.transAxes, fontsize=11, color='#CCCCCC',
    ha='center', va='center', fontweight='bold')
ax.text(0.02, 0.973, '●  ●  ●', transform=ax.transAxes,
    fontsize=12, color='#888', ha='left', va='center')

# Onglet fichier
ax.add_patch(plt.Rectangle((0, 0.90), 0.12, 0.05,
    transform=ax.transAxes, facecolor='#1E1E1E', edgecolor='#007ACC', linewidth=1.5, clip_on=False))
ax.text(0.06, 0.925, '.env', transform=ax.transAxes,
    fontsize=10, color='#CCCCCC', ha='center', va='center')

# Numéros de ligne + code
lines = [
    (1,  'comment', '# ─────────────────────────────────────────────────────────'),
    (2,  'comment', '# Configuration sécurisée — Groupe Novi — Projet IA'),
    (3,  'comment', '# NE JAMAIS versionner ce fichier (.gitignore)'),
    (4,  'comment', '# ─────────────────────────────────────────────────────────'),
    (5,  'blank',   ''),
    (6,  'comment', '# — Base de données MySQL (WooCommerce) —'),
    (7,  'key',     'DB_HOST'),
    (8,  'key',     'DB_PORT'),
    (9,  'key',     'DB_NAME'),
    (10, 'key',     'DB_USER'),
    (11, 'secret',  'DB_PASS'),
    (12, 'blank',   ''),
    (13, 'comment', '# — API Brevo (CRM) —'),
    (14, 'secret',  'BREVO_API_KEY'),
    (15, 'blank',   ''),
    (16, 'comment', '# — Modèle XGBoost —'),
    (17, 'key',     'MODEL_PATH'),
    (18, 'key',     'DECISION_THRESHOLD'),
    (19, 'blank',   ''),
    (20, 'comment', '# — Sécurité & RGPD —'),
    (21, 'secret',  'PSEUDO_SALT'),
    (22, 'key',     'LOG_CONSENT_CHANGES'),
    (23, 'key',     'DATA_RETENTION_DAYS'),
    (24, 'blank',   ''),
    (25, 'comment', '# — Environnement —'),
    (26, 'key',     'APP_ENV'),
    (27, 'key',     'DEBUG'),
    (28, 'key',     'PORT'),
]

values = {
    'DB_HOST': '=localhost',
    'DB_PORT': '=3306',
    'DB_NAME': '=sessions_novi',
    'DB_USER': '=novi_ia_user',
    'DB_PASS': '=***********************',
    'BREVO_API_KEY': '=*************************************',
    'MODEL_PATH': '=./models/xgb_abandon_predictor.pkl',
    'DECISION_THRESHOLD': '=0.80',
    'PSEUDO_SALT': '=*************************',
    'LOG_CONSENT_CHANGES': '=true',
    'DATA_RETENTION_DAYS': '=365',
    'APP_ENV': '=production',
    'DEBUG': '=false',
    'PORT': '=8000',
}

colors = {
    'comment': '#6A9955',
    'key': '#9CDCFE',
    'secret': '#E06C75',
    'blank': '#FFFFFF',
}
val_color = '#CE9178'

n_lines = len(lines)
code_top = 0.88
code_bot = 0.04
line_h = (code_top - code_bot) / n_lines

# Fond éditeur ligne paire/impaire
for i in range(n_lines):
    y = code_top - (i+1)*line_h
    if i % 2 == 0:
        ax.add_patch(plt.Rectangle((0.05, y), 0.95, line_h,
            transform=ax.transAxes, facecolor='#252526', edgecolor='none', clip_on=False))

for i, (num, kind, key) in enumerate(lines):
    y = code_top - (i+0.5)*line_h
    # Numéro de ligne
    ax.text(0.035, y, str(num), transform=ax.transAxes,
        fontsize=9.5, color='#6B6B6B', ha='right', va='center', fontfamily='monospace')
    if kind == 'blank':
        continue
    # Contenu
    if kind == 'comment':
        ax.text(0.045, y, '  ' + key, transform=ax.transAxes,
            fontsize=9.5, color=colors[kind], ha='left', va='center', fontfamily='monospace')
    else:
        val = values.get(key, '=...')
        ax.text(0.045, y, '  ' + key, transform=ax.transAxes,
            fontsize=9.5, color=colors[kind], ha='left', va='center', fontfamily='monospace')
        ax.text(0.045 + len(key)*0.0065 + 0.005, y, val, transform=ax.transAxes,
            fontsize=9.5, color=val_color, ha='left', va='center', fontfamily='monospace')

# Barre status bas
ax.add_patch(FancyBboxPatch((0, 0), 1, 0.04, transform=ax.transAxes,
    boxstyle="square,pad=0", facecolor='#007ACC', edgecolor='none', clip_on=False))
ax.text(0.02, 0.02, '🔒  .env  |  RGPD Compliant  |  UTF-8  |  Ln 28  |  Python dotenv',
    transform=ax.transAxes, fontsize=9, color='#FFFFFF',
    ha='left', va='center')

plt.tight_layout(pad=0)
plt.savefig('/sessions/upbeat-sweet-faraday/mnt/outputs/chart_code_screenshot.png',
            dpi=150, bbox_inches='tight', facecolor='#1E1E1E')
plt.close()
print("Code screenshot OK")

print("Toutes les images corrigées !")
