import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUT = "/sessions/upbeat-sweet-faraday/mnt/outputs/"

# ─── 1. DB "DBeaver" screenshot ───────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(12, 5.5))
fig.patch.set_facecolor('#2B2B2B')
ax.set_facecolor('#3C3F41')

ax.add_patch(patches.FancyBboxPatch((0.0,0.92),1.0,0.08,transform=ax.transAxes,
    boxstyle="square,pad=0",facecolor='#4A4A4A',edgecolor='none',zorder=5))
ax.text(0.02,0.955,'●',transform=ax.transAxes,fontsize=12,color='#FF5F57',va='center')
ax.text(0.045,0.955,'●',transform=ax.transAxes,fontsize=12,color='#FEBC2E',va='center')
ax.text(0.07,0.955,'●',transform=ax.transAxes,fontsize=12,color='#28C840',va='center')
ax.text(0.5,0.955,'DBeaver — sessions_novi_dataset  |  SELECT * FROM sessions LIMIT 10',
        transform=ax.transAxes,fontsize=9.5,color='#CCCCCC',va='center',ha='center')

ax.add_patch(patches.FancyBboxPatch((0.0,0.83),0.32,0.075,transform=ax.transAxes,
    boxstyle="square,pad=0",facecolor='#2B2B2B',edgecolor='none',zorder=5))
ax.text(0.02,0.868,'sessions_novi_dataset',transform=ax.transAxes,fontsize=8.5,color='#9DAFBF',va='center')

ax.add_patch(patches.FancyBboxPatch((0.0,0.72),1.0,0.10,transform=ax.transAxes,
    boxstyle="square,pad=0",facecolor='#1E1F22',edgecolor='none',zorder=5))
ax.text(0.02,0.775,'SELECT  session_id, device_type, page_load_avg, checkout_time, js_error_count, cart_value, cart_item_count, is_abandoned',
        transform=ax.transAxes,fontsize=8.5,color='#6897BB',va='center',family='monospace')
ax.text(0.02,0.740,'FROM  sessions  LIMIT  10;',
        transform=ax.transAxes,fontsize=8.5,color='#CC7832',va='center',family='monospace')

cols=['session_id','device_type','page_load_avg','checkout_time','js_error_count','cart_value','cart_item_count','is_abandoned']
col_x=[0.01,0.12,0.23,0.35,0.46,0.57,0.68,0.79]

ax.add_patch(patches.FancyBboxPatch((0.0,0.64),1.0,0.065,transform=ax.transAxes,
    boxstyle="square,pad=0",facecolor='#4C5052',edgecolor='none',zorder=5))
for col,x in zip(cols,col_x):
    ax.text(x+0.005,0.672,col,transform=ax.transAxes,fontsize=7.8,
            color='#F8F8F2',va='center',fontweight='bold',family='monospace')

rows_data=[
    ('SES-10001','Desktop','3.42','143','1','72.50','3','1'),
    ('SES-10002','Mobile','5.18','212','3','45.00','2','1'),
    ('SES-10003','Desktop','2.10','98','0','120.30','5','0'),
    ('SES-10004','Mobile','6.32','310','4','28.99','1','1'),
    ('SES-10005','Tablet','2.95','115','0','95.00','4','0'),
    ('SES-10006','Mobile','4.88','195','2','55.25','2','1'),
    ('SES-10007','Desktop','1.97','88','0','210.00','7','0'),
    ('SES-10008','Mobile','7.20','402','5','19.90','1','1'),
    ('SES-10009','Desktop','3.55','160','1','65.75','3','1'),
    ('SES-10010','Tablet','2.45','108','0','85.00','3','0'),
]
row_colors=['#3C3F41','#414547']
for r_idx,row in enumerate(rows_data):
    y=0.64-(r_idx+1)*0.061
    ax.add_patch(patches.FancyBboxPatch((0.0,y),1.0,0.060,transform=ax.transAxes,
        boxstyle="square,pad=0",facecolor=row_colors[r_idx%2],edgecolor='none',zorder=4))
    for val,x in zip(row,col_x):
        tc='#A9B7C6' if r_idx%2==0 else '#C5C8C6'
        if val in('1','0'):
            tc='#FF6B6B' if val=='1' else '#6BCB77'
        ax.text(x+0.005,y+0.030,val,transform=ax.transAxes,fontsize=7.5,
                color=tc,va='center',family='monospace')

ax.add_patch(patches.FancyBboxPatch((0.0,0.0),1.0,0.04,transform=ax.transAxes,
    boxstyle="square,pad=0",facecolor='#4A4A4A',edgecolor='none',zorder=5))
ax.text(0.02,0.020,'10 rows fetched in 0.042 sec  |  MySQL 8.0  |  sessions_novi  |  localhost:3306',
        transform=ax.transAxes,fontsize=8,color='#9DAFBF',va='center')

ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
fig.tight_layout(pad=0)
fig.savefig(OUT+"chart_db_screenshot.png",dpi=150,bbox_inches='tight',facecolor='#2B2B2B')
plt.close()
print("DB screenshot OK")

# ─── 2. VS Code .env screenshot ───────────────────────────────────────────────
fig,ax=plt.subplots(figsize=(12,5))
fig.patch.set_facecolor('#1E1F22')
ax.set_facecolor('#1E1F22')

ax.add_patch(patches.FancyBboxPatch((0.0,0.92),1.0,0.08,transform=ax.transAxes,
    boxstyle="square,pad=0",facecolor='#3C3F41',edgecolor='none',zorder=5))
ax.text(0.02,0.955,'●',transform=ax.transAxes,fontsize=12,color='#FF5F57',va='center')
ax.text(0.045,0.955,'●',transform=ax.transAxes,fontsize=12,color='#FEBC2E',va='center')
ax.text(0.07,0.955,'●',transform=ax.transAxes,fontsize=12,color='#28C840',va='center')
ax.text(0.5,0.955,'VS Code — .env — projet_novi_ia/',
        transform=ax.transAxes,fontsize=9.5,color='#CCCCCC',va='center',ha='center')

ax.add_patch(patches.FancyBboxPatch((0.0,0.83),0.10,0.075,transform=ax.transAxes,
    boxstyle="square,pad=0",facecolor='#1E1F22',edgecolor='none',zorder=5))
ax.text(0.015,0.868,'.env',transform=ax.transAxes,fontsize=9,color='#CCCCCC',va='center')
ax.add_patch(patches.FancyBboxPatch((0.10,0.83),0.15,0.075,transform=ax.transAxes,
    boxstyle="square,pad=0",facecolor='#3C3F41',edgecolor='none',zorder=5))
ax.text(0.115,0.868,'model_train.py',transform=ax.transAxes,fontsize=9,color='#888',va='center')

ax.add_patch(patches.FancyBboxPatch((0.0,0.0),0.03,0.83,transform=ax.transAxes,
    boxstyle="square,pad=0",facecolor='#2B2B2B',edgecolor='none',zorder=5))

code_lines=[
    (1,'# ─────────────────────────────────────────────────────','#606366'),
    (2,'# Configuration securisee — Groupe Novi — Projet IA','#606366'),
    (3,'# NE JAMAIS versionner ce fichier (.gitignore)','#606366'),
    (4,'# ─────────────────────────────────────────────────────','#606366'),
    (5,'','#A9B7C6'),
    (6,'# ── Base de donnees MySQL (WooCommerce) ──','#606366'),
    (7,'DB_HOST=localhost','#A9B7C6'),
    (8,'DB_PORT=3306','#A9B7C6'),
    (9,'DB_NAME=sessions_novi','#A9B7C6'),
    (10,'DB_USER=novi_ia_user','#A9B7C6'),
    (11,'DB_PASS=***********************','#FF6B6B'),
    (12,'','#A9B7C6'),
    (13,'# ── API Brevo (CRM) ──','#606366'),
    (14,'BREVO_API_KEY=************************************','#FF6B6B'),
    (15,'','#A9B7C6'),
    (16,'# ── Modele XGBoost ──','#606366'),
    (17,'MODEL_PATH=./models/xgb_abandon_predictor.pkl','#6897BB'),
    (18,'DECISION_THRESHOLD=0.80','#6897BB'),
    (19,'','#A9B7C6'),
    (20,'# ── Securite & RGPD ──','#606366'),
    (21,'PSEUDO_SALT=**************************','#FF6B6B'),
    (22,'GDPR_CONSENT_REQUIRED=true','#6A8759'),
]
for ln,text,color in code_lines:
    y=0.80-(ln-1)*0.036
    if y<0.04:break
    ax.text(0.035,y,str(ln).rjust(3),transform=ax.transAxes,fontsize=8,
            color='#555',va='top',family='monospace')
    ax.text(0.07,y,text,transform=ax.transAxes,fontsize=8.5,
            color=color,va='top',family='monospace')

ax.add_patch(patches.FancyBboxPatch((0.0,0.0),1.0,0.04,transform=ax.transAxes,
    boxstyle="square,pad=0",facecolor='#21D18C',edgecolor='none',zorder=5))
ax.text(0.02,0.020,'main  ●  UTF-8  ●  .env  ●  Git: projet_novi_ia  ●  .gitignore: OK',
        transform=ax.transAxes,fontsize=8,color='#1E1F22',va='center',fontweight='bold')

ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
fig.tight_layout(pad=0)
fig.savefig(OUT+"chart_code_screenshot.png",dpi=150,bbox_inches='tight',facecolor='#1E1F22')
plt.close()
print("Code screenshot OK")
