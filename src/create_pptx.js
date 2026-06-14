const pptxgen = require("/sessions/upbeat-sweet-faraday/mnt/outputs/node_modules/pptxgenjs");

let pres = new pptxgen();
pres.layout = 'LAYOUT_16x9';
pres.author = 'Troteseil Lucas';
pres.title = 'Prediction Abandon de Panier - Groupe Novi';

// Palette: dark purple (dominant) + ice blue + white accent
const C = {
  darkPurple: '2D1B69',   // dominant bg
  purple:     '6B2D8B',   // mid purple
  lightPurple:'9B59B6',
  iceBlue:    'B8C7E8',
  white:      'FFFFFF',
  offWhite:   'F4F1FB',
  lightGray:  'E8E4F0',
  green:      '27AE60',
  red:        'E74C3C',
  gold:       'F39C12',
  darkText:   '1A0A2E',
};

const IMG = '/sessions/upbeat-sweet-faraday/mnt/outputs/';

function titleCard(slide, label, color=C.lightPurple) {
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x:0.4, y:0.15, w:2.2, h:0.45,
    fill:{color}, rectRadius:0.08
  });
  slide.addText(label, {
    x:0.4, y:0.15, w:2.2, h:0.45,
    fontSize:11, bold:true, color:C.white,
    align:'center', valign:'middle', margin:0
  });
}

function slideNum(slide, n) {
  slide.addText(`${n} / 14`, {
    x:8.8, y:5.2, w:0.9, h:0.3, fontSize:10, color:C.iceBlue, align:'right'
  });
}

// ════════════════════════════════════════════════════════════
// SLIDE 1 — TITRE
// ════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = {color: C.darkPurple};

  // Large decorative circle
  s.addShape(pres.shapes.OVAL, {x:7.2, y:-1.0, w:5.5, h:5.5,
    fill:{color:C.purple, transparency:75}});
  s.addShape(pres.shapes.OVAL, {x:7.8, y:-0.4, w:3.8, h:3.8,
    fill:{color:C.lightPurple, transparency:80}});

  s.addText('MASTERE 1 DATA & IA', {
    x:0.6, y:0.9, w:8, h:0.5,
    fontSize:13, bold:true, color:C.iceBlue, charSpacing:4
  });
  s.addText('Prediction de l\'Abandon\nde Panier en Temps Reel', {
    x:0.6, y:1.55, w:8.2, h:1.8,
    fontSize:38, bold:true, color:C.white,
    align:'left', lineSpacingMultiple:1.1
  });
  s.addText('Modele XGBoost applique a l\'e-commerce du Groupe Novi', {
    x:0.6, y:3.35, w:7.5, h:0.5,
    fontSize:15, color:C.iceBlue, italic:true
  });
  // Separator line
  s.addShape(pres.shapes.LINE, {x:0.6, y:4.05, w:3.5, h:0,
    line:{color:C.lightPurple, width:2}});
  s.addText([
    {text:'Troteseil Lucas', options:{bold:true, breakLine:true}},
    {text:'Janvier 2026 — Juin 2026', options:{italic:true}},
  ], {x:0.6, y:4.2, w:5, h:0.9, fontSize:13, color:C.iceBlue});

  s.addText('Nexa Digital School', {
    x:7.5, y:5.1, w:2.3, h:0.4, fontSize:11, color:C.lightPurple,
    align:'right', italic:true
  });
  s.addNotes('Bonjour, je suis Lucas Troteseil. Mon mémoire porte sur la prédiction de l\'abandon de panier en temps réel à l\'aide du Machine Learning, appliqué aux boutiques e-commerce du Groupe Novi.');
}

// ════════════════════════════════════════════════════════════
// SLIDE 2 — PLAN
// ════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = {color: C.offWhite};
  titleCard(s, '0. PLAN DE LA PRESENTATION');
  slideNum(s, 2);

  s.addText('Plan de la presentation', {
    x:0.5, y:0.7, w:9, h:0.7, fontSize:28, bold:true, color:C.darkPurple
  });

  const items = [
    ['1', 'Contexte — Le Groupe Novi & ecosysteme data'],
    ['2', 'Etude de marche & analyse concurrentielle'],
    ['3', 'Problematique & solution IA proposee'],
    ['4', 'Pilotage Scrum & planification (Gantt)'],
    ['5', 'Exploitation des donnees & modele XGBoost'],
    ['6', 'Visualisation & tableau de bord'],
    ['7', 'Resultats, contraintes & evolutions'],
  ];
  items.forEach(([num, text], i) => {
    const y = 1.5 + i * 0.55;
    s.addShape(pres.shapes.OVAL, {x:0.5, y:y+0.02, w:0.42, h:0.42,
      fill:{color:C.purple}});
    s.addText(num, {x:0.5, y:y+0.02, w:0.42, h:0.42,
      fontSize:14, bold:true, color:C.white, align:'center', valign:'middle', margin:0});
    s.addText(text, {x:1.1, y:y+0.04, w:8.4, h:0.42,
      fontSize:14, color:C.darkText, valign:'middle'});
  });
  s.addNotes('Voici le plan de ma présentation. Je vais couvrir en 15 minutes le contexte de l\'entreprise, la problématique métier, la solution IA développée, et les résultats obtenus.');
}

// ════════════════════════════════════════════════════════════
// SLIDE 3 — GROUPE NOVI
// ════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = {color: C.darkPurple};
  titleCard(s, '1. CONTEXTE', C.purple);
  slideNum(s, 3);

  s.addText('Le Groupe Novi', {
    x:0.5, y:0.7, w:9, h:0.6, fontSize:30, bold:true, color:C.white
  });
  s.addText('Acteur francais multimarque — Beaute, Bien-etre & Cosmetique', {
    x:0.5, y:1.25, w:9, h:0.4, fontSize:14, color:C.iceBlue, italic:true
  });

  const brands = [
    ['Les Senteurs Gourmandes', 'Parfumerie de niche\n& tradition', 'C39BD3'],
    ['Pur Eden', 'Cosmetique\nnaturelle & bio', '27AE60'],
    ['Physiomins', 'Dietetique\n& minceur', '3498DB'],
    ['Jozz Beauty', 'Beaute &\nbien-etre', 'E67E22'],
  ];
  brands.forEach(([name, desc, col], i) => {
    const x = 0.4 + i * 2.35;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, {x, y:1.85, w:2.15, h:2.1,
      fill:{color:col, transparency:20}, rectRadius:0.12});
    s.addText(name, {x, y:1.9, w:2.15, h:0.65,
      fontSize:11, bold:true, color:C.white, align:'center', valign:'middle'});
    s.addText(desc, {x, y:2.6, w:2.15, h:0.9,
      fontSize:10, color:C.white, align:'center', valign:'top'});
  });

  s.addShape(pres.shapes.ROUNDED_RECTANGLE, {x:0.4, y:4.15, w:9.2, h:1.1,
    fill:{color:'FFFFFF', transparency:88}, rectRadius:0.1});
  s.addText([
    {text:'Ecosysteme tech : ', options:{bold:true}},
    {text:'WordPress / WooCommerce • Google Cloud / Kinsta • Brevo CRM • Google Analytics • Hotjar', options:{}}
  ], {x:0.5, y:4.2, w:9, h:1.0, fontSize:12, color:C.white, valign:'middle'});
  s.addNotes('Le Groupe Novi est un acteur multimarque du secteur beauté. Son infrastructure e-commerce génère en permanence des données comportementales précieuses : logs de navigation, métriques de performance web, historiques de commandes WooCommerce.');
}

// ════════════════════════════════════════════════════════════
// SLIDE 4 — MARCHE & ABANDON
// ════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = {color: C.offWhite};
  titleCard(s, '2. ETUDE DE MARCHE');
  slideNum(s, 4);

  s.addText('Le defi : 70% des paniers sont abandonnes', {
    x:0.5, y:0.7, w:9, h:0.65, fontSize:26, bold:true, color:C.darkPurple
  });

  // Big stat
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, {x:0.4, y:1.5, w:3.5, h:2.5,
    fill:{color:C.red, transparency:10}, rectRadius:0.15});
  s.addText('70%', {x:0.4, y:1.6, w:3.5, h:1.2,
    fontSize:72, bold:true, color:C.white, align:'center', valign:'middle'});
  s.addText('taux d\'abandon\nmoyen e-commerce\n(Baymard Institute)', {
    x:0.4, y:2.8, w:3.5, h:1.1, fontSize:12, color:C.white, align:'center'});

  const reasons = [
    'Frais de port inattendus',
    'Creation de compte obligatoire',
    'Temps de chargement trop long',
    'Processus de paiement complexe',
    'Manque de reassurance client',
  ];
  s.addText('Principales causes d\'abandon :', {
    x:4.2, y:1.5, w:5.5, h:0.5, fontSize:13, bold:true, color:C.darkPurple});
  s.addText(
    reasons.map(r => ({text: r, options:{bullet:true, breakLine:true}})),
    {x:4.2, y:2.0, w:5.5, h:2.2, fontSize:13, color:C.darkText}
  );

  s.addText('Notre reponse : un modele IA qui anticipe l\'abandon AVANT qu\'il ne se produise.', {
    x:0.4, y:4.25, w:9.2, h:0.75, fontSize:13, bold:true, color:C.purple,
    align:'center', valign:'middle'
  });
  s.addNotes('Le marché de la cosmétique en ligne est fortement impacté par l\'abandon de panier. Selon le Baymard Institute, 70% des paniers sont abandonnés. Pour le Groupe Novi, cela représente un manque à gagner significatif qu\'un modèle de Machine Learning peut contribuer à réduire.');
}

// ════════════════════════════════════════════════════════════
// SLIDE 5 — PROBLEMATIQUE
// ════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = {color: C.darkPurple};
  titleCard(s, '3. PROBLEMATIQUE', C.purple);
  slideNum(s, 5);

  s.addText('Problematique centrale', {
    x:0.5, y:0.7, w:9, h:0.55, fontSize:28, bold:true, color:C.white});

  s.addShape(pres.shapes.ROUNDED_RECTANGLE, {x:0.5, y:1.4, w:9, h:1.5,
    fill:{color:C.purple, transparency:20}, rectRadius:0.15});
  s.addText(
    '"Comment la modelisation du comportement de navigation et des metriques de performance web permet-elle de predire l\'abandon de panier en temps reel et de declencher des actions de retention ciblees ?"',
    {x:0.6, y:1.45, w:8.8, h:1.4, fontSize:14, italic:true, color:C.white, valign:'middle', align:'center'}
  );

  const steps = [
    ['Capture', 'Logs session\n+ metriques web\nen temps reel', '1'],
    ['Scoring IA', 'Modele XGBoost\ncalcule probabilite\nd\'abandon (0-100%)', '2'],
    ['Action', 'Si score > 80%\ncode promo ou\nwebhook Brevo', '3'],
  ];
  steps.forEach(([title, desc, num], i) => {
    const x = 1.0 + i * 2.8;
    s.addShape(pres.shapes.OVAL, {x:x+0.8, y:3.1, w:0.55, h:0.55,
      fill:{color:C.gold}});
    s.addText(num, {x:x+0.8, y:3.1, w:0.55, h:0.55,
      fontSize:16, bold:true, color:C.white, align:'center', valign:'middle', margin:0});
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, {x, y:3.75, w:2.55, h:1.5,
      fill:{color:'FFFFFF', transparency:85}, rectRadius:0.1});
    s.addText(title, {x, y:3.78, w:2.55, h:0.42,
      fontSize:13, bold:true, color:C.iceBlue, align:'center'});
    s.addText(desc, {x, y:4.2, w:2.55, h:1.0,
      fontSize:11, color:C.white, align:'center'});
    if(i<2) s.addShape(pres.shapes.LINE,
      {x:x+2.6, y:3.95, w:0.2, h:0, line:{color:C.gold, width:2}});
  });
  s.addNotes('La problématique émerge de l\'observation terrain : les métriques de performance web (temps de chargement, erreurs JS) sont corrélées aux comportements d\'abandon. La solution se décompose en 3 phases : capture des signaux, scoring IA, action de rétention ciblée.');
}

// ════════════════════════════════════════════════════════════
// SLIDE 6 — METHODE & GANTT
// ════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = {color: C.offWhite};
  titleCard(s, '4. PILOTAGE PROJET');
  slideNum(s, 6);

  s.addText('Methodologie Scrum — 9 mois / 12 Sprints', {
    x:0.5, y:0.7, w:9, h:0.6, fontSize:26, bold:true, color:C.darkPurple});

  s.addImage({path: IMG+'chart_gantt.png', x:0.4, y:1.4, w:9.2, h:3.8,
    sizing:{type:'contain', w:9.2, h:3.8}});
  s.addNotes('Le projet a été piloté en méthode Scrum avec des sprints de 2-3 semaines. Le Gantt couvre 9 mois de travail répartis en 5 grandes phases : cadrage, EDA, modélisation, dataviz, et finalisation.');
}

// ════════════════════════════════════════════════════════════
// SLIDE 7 — DONNEES
// ════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = {color: C.darkPurple};
  titleCard(s, '5. DONNEES', C.purple);
  slideNum(s, 7);

  s.addText('Architecture des donnees', {
    x:0.5, y:0.7, w:9, h:0.55, fontSize:28, bold:true, color:C.white});

  const sources = [
    ['Source 1', 'WooCommerce\n(MySQL)', 'Commandes, produits,\nclients', '3498DB'],
    ['Source 2', 'Logs\nnavigation', 'Sessions, clics,\ntemps pages', '27AE60'],
    ['Source 3', 'Metriques\nweb', 'Core Web Vitals,\nJS errors, latence', 'E67E22'],
  ];
  sources.forEach(([label, name, detail, col], i) => {
    const x = 0.4 + i * 3.1;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, {x, y:1.4, w:2.8, h:2.2,
      fill:{color:col, transparency:20}, rectRadius:0.12});
    s.addText(label, {x, y:1.4, w:2.8, h:0.45,
      fontSize:10, bold:true, color:C.white, align:'center', charSpacing:2});
    s.addText(name, {x, y:1.85, w:2.8, h:0.7,
      fontSize:13, bold:true, color:C.white, align:'center'});
    s.addText(detail, {x, y:2.55, w:2.8, h:0.9,
      fontSize:11, color:C.white, align:'center'});
  });

  s.addText('Dataset final : 1 000 sessions  •  8 variables  •  70% Train / 30% Test  •  Format CSV', {
    x:0.4, y:3.8, w:9.2, h:0.55,
    fontSize:12, bold:true, color:C.gold, align:'center'});

  // DB screenshot removed (dark theme conflicts with slide bg)
  s.addNotes('Le dataset fictif generé contient 1000 sessions avec 8 variables: device_type, page_load_avg, checkout_time, js_error_count, cart_value, cart_item_count, pages_visited, is_abandoned. Le split 70/30 respecte les consignes du cahier des charges.');
}

// ════════════════════════════════════════════════════════════
// SLIDE 8 — MODELE XGBOOST
// ════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = {color: C.offWhite};
  titleCard(s, '5. MODELISATION');
  slideNum(s, 8);

  s.addText('XGBoost — Classification binaire', {
    x:0.5, y:0.7, w:6, h:0.6, fontSize:26, bold:true, color:C.darkPurple});

  const metrics = [
    ['F1-Score', '0.92', C.green],
    ['Accuracy', '0.89', C.purple],
    ['Precision', '0.92', '3498DB'],
    ['Rappel', '0.93', 'E67E22'],
  ];
  metrics.forEach(([label, val, col], i) => {
    const x = 6.0 + (i%2)*1.95, y = 0.65 + Math.floor(i/2)*1.3;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, {x, y, w:1.8, h:1.15,
      fill:{color:col, transparency:12}, rectRadius:0.1});
    s.addText(val, {x, y:y+0.05, w:1.8, h:0.65,
      fontSize:28, bold:true, color:C.white, align:'center'});
    s.addText(label, {x, y:y+0.72, w:1.8, h:0.35,
      fontSize:10, color:C.white, align:'center'});
  });

  s.addText([
    {text:'Principe du Gradient Boosting :\n', options:{bold:true, breakLine:false}},
    {text:'XGBoost construit une sequence d\'arbres de decision iteratifs. Chaque arbre corrige les erreurs du precedent (descente de gradient). La regularisation L1/L2 evite le surapprentissage (overfitting) sur nos metriques web fluctuantes.', options:{}}
  ], {x:0.5, y:1.45, w:5.4, h:1.8, fontSize:12, color:C.darkText, valign:'top'});

  s.addText('Justification F1-Score : dataset desequilibre (70% abandons).', {
    x:0.5, y:3.25, w:5.4, h:0.45, fontSize:11, italic:true, color:C.purple});

  s.addImage({path: IMG+'chart_confusion_matrix.png', x:0.4, y:3.75, w:4.5, h:1.7,
    sizing:{type:'contain', w:4.5, h:1.7}});
  s.addImage({path: IMG+'chart_feature_importance.png', x:5.0, y:3.2, w:4.8, h:2.3,
    sizing:{type:'contain', w:4.8, h:2.3}});

  s.addNotes('XGBoost a été choisi pour sa performance sur les données tabulaires déséquilibrées. Le F1-Score de 0.92 indique que le modèle identifie précisément les abandons réels tout en minimisant les fausses alertes qui généreraient des promotions inutiles.');
}

// ════════════════════════════════════════════════════════════
// SLIDE 9 — EXPLORATION VISUELLE
// ════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = {color: C.darkPurple};
  titleCard(s, '6. DATAVIZ — EDA', C.purple);
  slideNum(s, 9);

  s.addText('Exploration Visuelle des Donnees (EDA)', {
    x:0.5, y:0.7, w:9, h:0.55, fontSize:26, bold:true, color:C.white});

  s.addImage({path: IMG+'chart_boxplot.png', x:0.3, y:1.35, w:4.7, h:2.9,
    sizing:{type:'contain', w:4.7, h:2.9}});
  s.addImage({path: IMG+'chart_heatmap.png', x:5.1, y:1.35, w:4.7, h:2.9,
    sizing:{type:'contain', w:4.7, h:2.9}});

  s.addShape(pres.shapes.ROUNDED_RECTANGLE, {x:0.3, y:4.35, w:4.7, h:1.0,
    fill:{color:'FFFFFF', transparency:85}, rectRadius:0.08});
  s.addText('Boxplot : la mediane de chargement est +1.2s plus elevee pour les paniers abandonnes.', {
    x:0.3, y:4.38, w:4.7, h:0.95, fontSize:11, color:C.white, valign:'middle', align:'center'});

  s.addShape(pres.shapes.ROUNDED_RECTANGLE, {x:5.1, y:4.35, w:4.7, h:1.0,
    fill:{color:'FFFFFF', transparency:85}, rectRadius:0.08});
  s.addText('Heatmap : forte correlation entre erreurs JS et temps de checkout.', {
    x:5.1, y:4.38, w:4.7, h:0.95, fontSize:11, color:C.white, valign:'middle', align:'center'});

  s.addNotes('L\'EDA a validé nos hypothèses métier. Le boxplot confirme que le temps de chargement est significativement plus élevé pour les sessions abandonnées. La heatmap de corrélation révèle une forte liaison entre les erreurs JavaScript et le temps passé sur la page de checkout.');
}

// ════════════════════════════════════════════════════════════
// SLIDE 10 — DASHBOARD
// ════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = {color: C.offWhite};
  titleCard(s, '6. DASHBOARD');
  slideNum(s, 10);

  s.addText('Tableau de bord operationnel', {
    x:0.5, y:0.7, w:9, h:0.55, fontSize:26, bold:true, color:C.darkPurple});

  s.addImage({path: IMG+'chart_dashboard.png', x:0.3, y:1.35, w:9.4, h:4.05,
    sizing:{type:'contain', w:9.4, h:4.05}});

  s.addNotes('Le tableau de bord centralise : KPIs clés (taux abandon, F1-Score, CA potentiellement sauvé), distribution des sessions par niveau de risque IA, et top 5 des variables prédictives. Il est conçu pour les équipes marketing et e-commerce du Groupe Novi.');
}

// ════════════════════════════════════════════════════════════
// SLIDE 11 — RESULTATS
// ════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = {color: C.darkPurple};
  titleCard(s, '7. RESULTATS', C.purple);
  slideNum(s, 11);

  s.addText('Resultats & impact metier', {
    x:0.5, y:0.7, w:9, h:0.55, fontSize:28, bold:true, color:C.white});

  const results = [
    ['F1-Score', '0.92', 'Haute precision de detection', C.green],
    ['CA recupere', '~18K€/mois', 'Estimation base sur panier moyen 65€', C.gold],
    ['Faux positifs', 'Minimises', 'Promotions uniquement pertinentes', '3498DB'],
    ['Delai seuil', '< 200ms', 'Inference temps reel en production', C.lightPurple],
  ];
  results.forEach(([label, val, desc, col], i) => {
    const x = 0.4 + (i%2)*4.8, y = 1.45 + Math.floor(i/2)*1.65;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, {x, y, w:4.5, h:1.45,
      fill:{color:col, transparency:15}, rectRadius:0.12});
    s.addText(label, {x:x+0.15, y:y+0.1, w:4.2, h:0.38,
      fontSize:11, bold:true, color:C.white, charSpacing:2});
    s.addText(val, {x:x+0.15, y:y+0.45, w:2.8, h:0.55,
      fontSize:22, bold:true, color:C.white});
    s.addText(desc, {x:x+0.15, y:y+0.98, w:4.2, h:0.38,
      fontSize:10, italic:true, color:C.white});
  });

  s.addNotes('Les résultats démontrent la pertinence du modèle : F1-Score de 0.92, estimation d\'environ 18 000€ de CA récupéré par mois, et une inférence en temps réel inférieure à 200ms pour ne pas impacter l\'expérience utilisateur.');
}

// ════════════════════════════════════════════════════════════
// SLIDE 12 — CONTRAINTES & RISQUES
// ════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = {color: C.offWhite};
  titleCard(s, '7. RISQUES');
  slideNum(s, 12);

  s.addText('Contraintes, risques & evolutions', {
    x:0.5, y:0.7, w:9, h:0.6, fontSize:24, bold:true, color:C.darkPurple});

  const risks = [
    ['⚠', 'RGPD & Cookies', 'Evolution des lois sur le consentement\npourrait reduire le volume de donnees collectees', C.red],
    ['⚠', 'Model Drift', 'Les comportements d\'achat evoluent.\nReentrainement regulier requis (MLOps)', C.gold],
    ['⚠', 'Latence inference', 'L\'IA ne doit pas ralentir la navigation\n→ infrastructure cloud reactive indispensable', C.purple],
  ];
  risks.forEach(([icon, title, desc, col], i) => {
    const y = 1.45 + i*1.2;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, {x:0.4, y, w:9.2, h:1.05,
      fill:{color:col, transparency:88}, rectRadius:0.1,
      shadow:{type:'outer', color:'000000', blur:4, offset:2, angle:45, opacity:0.08}});
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, {x:0.4, y, w:1.1, h:1.05,
      fill:{color:col, transparency:20}, rectRadius:0.1});
    s.addText(title, {x:1.6, y:y+0.08, w:3.5, h:0.38,
      fontSize:13, bold:true, color:C.darkPurple});
    s.addText(desc, {x:1.6, y:y+0.46, w:7.8, h:0.54,
      fontSize:12, color:C.darkText});
  });

  s.addText([
    {text:'Evolutions : ', options:{bold:true}},
    {text:'LSTM pour sequences temporelles  •  Pipeline MLOps (reentrain. auto)  •  Recommandation IA de l\'action de retention', options:{}}
  ], {x:0.4, y:5.1, w:9.2, h:0.38, fontSize:11, color:C.purple});
  s.addNotes('Trois risques principaux ont été identifiés : réglementaire avec l\'évolution du RGPD, technique avec la dérive du modèle dans le temps (model drift), et d\'infrastructure avec la nécessité d\'une inférence en temps réel non intrusive.');
}

// ════════════════════════════════════════════════════════════
// SLIDE 13 — CONCLUSION
// ════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = {color: C.darkPurple};
  titleCard(s, '8. CONCLUSION', C.purple);
  slideNum(s, 13);

  s.addText('Bilan du projet', {
    x:0.5, y:0.7, w:9, h:0.55, fontSize:28, bold:true, color:C.white});

  const points = [
    ['Competence data', 'Pipeline ML complet : ingestion → nettoyage → entrainement → evaluation → dataviz'],
    ['Impact metier', 'Solution operationnelle qui protege les marges ET optimise la retention client'],
    ['Double expertise', 'Pont entre expertise web e-commerce et Chef de Projet Data & IA'],
    ['Perspectives', 'Evolution vers Deep Learning (LSTM) et automatisation MLOps'],
  ];
  points.forEach(([title, desc], i) => {
    const y = 1.4 + i * 0.88;
    s.addShape(pres.shapes.LINE, {x:0.5, y:y+0.18, w:0, h:0.52,
      line:{color:C.gold, width:3}});
    s.addText(title, {x:0.75, y:y+0.05, w:2.5, h:0.35,
      fontSize:12, bold:true, color:C.gold});
    s.addText(desc, {x:0.75, y:y+0.4, w:8.8, h:0.42,
      fontSize:12, color:C.iceBlue});
  });

  s.addShape(pres.shapes.ROUNDED_RECTANGLE, {x:0.4, y:5.15, w:9.2, h:0.35,
    fill:{color:C.purple, transparency:30}, rectRadius:0.08});
  s.addText('Merci pour votre attention — Questions / Reponses', {
    x:0.4, y:5.15, w:9.2, h:0.35,
    fontSize:13, bold:true, color:C.white, align:'center', valign:'middle'});
  s.addNotes('Ce projet m\'a permis de démontrer ma capacité à mener un projet Data & IA de bout en bout, depuis la définition du besoin métier jusqu\'à la restitution des résultats via un tableau de bord opérationnel. Je reste disponible pour toute question technique ou métier.');
}

// ════════════════════════════════════════════════════════════
// SLIDE 14 — ENTRETIEN PRO
// ════════════════════════════════════════════════════════════
{
  let s = pres.addSlide();
  s.background = {color: C.offWhite};
  titleCard(s, 'ENTRETIEN PROFESSIONNEL');
  slideNum(s, 14);

  s.addText('Troteseil Lucas', {
    x:0.5, y:0.7, w:9, h:0.65, fontSize:30, bold:true, color:C.darkPurple});
  s.addText('Chef de Projet Data & IA — Mastere 1 Nexa Digital School', {
    x:0.5, y:1.3, w:9, h:0.45, fontSize:15, italic:true, color:C.purple});

  const infos = [
    ['Alternance', 'Groupe Novi — Developpeur Web & Data', C.purple],
    ['Expertise initiale', 'Architecture WordPress / WooCommerce / Performance web', '3498DB'],
    ['Competences acquises', 'Python • Machine Learning • XGBoost • Seaborn • SQL • RGPD', C.green],
    ['Objectif professionnel', 'Chef de Projet Data & IA dans l\'e-commerce ou la retail tech', C.gold],
  ];
  infos.forEach(([label, val, col], i) => {
    const y = 2.0 + i * 0.8;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, {x:0.4, y, w:9.2, h:0.65,
      fill:{color:col, transparency:88}, rectRadius:0.08});
    s.addText(label + ' :', {x:0.6, y:y+0.1, w:2.5, h:0.45,
      fontSize:12, bold:true, color:C.darkPurple});
    s.addText(val, {x:3.2, y:y+0.1, w:6.2, h:0.45,
      fontSize:12, color:C.darkText});
  });

  s.addText('particule05@gmail.com', {
    x:0.5, y:5.1, w:9, h:0.35, fontSize:12, color:C.lightPurple, align:'center'
  });
  s.addNotes('Slide de présentation professionnelle pour la partie entretien du jury. Synthèse du parcours, des compétences acquises et du projet professionnel.');
}

// ── Write ──────────────────────────────────────────────────
const OUT = '/sessions/upbeat-sweet-faraday/mnt/outputs/PREZ_NOVI_IA.pptx';
pres.writeFile({fileName: OUT}).then(() => {
  console.log('PPTX created:', OUT);
}).catch(e => console.error(e));
