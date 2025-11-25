from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.units import mm

def build_pdf(path: str):
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=20*mm, rightMargin=20*mm, topMargin=18*mm, bottomMargin=18*mm)
    s_title = styles["Title"]
    s_h = styles["Heading2"]
    s_p = styles["BodyText"]
    flow = []

    flow.append(Paragraph("Guide Complet du Projet: Firewall Log Analysis (A→Z)", s_title))
    flow.append(Spacer(1, 8))
    flow.append(Paragraph("Ce document décrit les étapes du projet de A à Z et explique le rôle de chaque fichier, avec un ordre logique des livrables.", s_p))

    flow.append(Spacer(1, 10))
    flow.append(Paragraph("A. Objectif et Périmètre", s_h))
    flow.append(Paragraph("Détecter des anomalies dans des logs de firewalls (Cisco ASA, Palo Alto, Fortinet) à l’aide d’un pipeline Python et présenter les résultats sur un tableau de bord web sécurisé (React/TypeScript + Node/Express + PostgreSQL).", s_p))

    flow.append(Spacer(1, 10))
    flow.append(Paragraph("B. Ingestion et Parsing", s_h))
    flow.append(Paragraph("• Collecte des logs (batch/stream) et gestion de rotation. • Parsing par fournisseur pour produire un schéma commun.", s_p))
    flow.append(Paragraph("Fichiers:", s_h))
    flow.append(Paragraph("firewall_anomaly/collectors/file_tailer.py:6 — Tailing en temps réel avec détection de rotation.", s_p))
    flow.append(Paragraph("firewall_anomaly/parsers/base.py:1 — Base parser (interface).", s_p))
    flow.append(Paragraph("firewall_anomaly/parsers/cisco_asa.py:7 — Parser Cisco ASA.", s_p))
    flow.append(Paragraph("firewall_anomaly/parsers/palo_alto.py:7 — Parser Palo Alto.", s_p))
    flow.append(Paragraph("firewall_anomaly/parsers/fortinet.py:7 — Parser Fortinet.", s_p))

    flow.append(Spacer(1, 10))
    flow.append(Paragraph("C. Prétraitement et Features", s_h))
    flow.append(Paragraph("• Normalisation des types, gestion des valeurs manquantes et outliers. • Extraction des features (IP→entier, ports, protocole, action, heure, jour de semaine).", s_p))
    flow.append(Paragraph("Fichiers:", s_h))
    flow.append(Paragraph("firewall_anomaly/preprocessing/pipeline.py:10 — Normalisation; :31 — Matrice de features.", s_p))

    flow.append(Spacer(1, 10))
    flow.append(Paragraph("D. Modèles d’Anomalies", s_h))
    flow.append(Paragraph("• Isolation Forest (contamination=auto). • One-Class SVM. • Autoencoder (MLP, reconstruction).", s_p))
    flow.append(Paragraph("Fichiers:", s_h))
    flow.append(Paragraph("firewall_anomaly/models/isolation_forest.py:6 — Fit/score/predict.", s_p))
    flow.append(Paragraph("firewall_anomaly/models/one_class_svm.py:5 — Fit/score/predict.", s_p))
    flow.append(Paragraph("firewall_anomaly/models/autoencoder.py:5 — Fit/score/predict (erreur de reconstruction).", s_p))

    flow.append(Spacer(1, 10))
    flow.append(Paragraph("E. Règles Baselines", s_h))
    flow.append(Paragraph("• Détection de scan de ports (distincts par source) et actions deny/drop.", s_p))
    flow.append(Paragraph("Fichiers:", s_h))
    flow.append(Paragraph("firewall_anomaly/rules/engine.py:10 — Règles et flags d’anomalie.", s_p))

    flow.append(Spacer(1, 10))
    flow.append(Paragraph("F. Évaluation et Visualisation Python", s_h))
    flow.append(Paragraph("• Métriques: précision, rappel, ROC AUC, taux de détection, taux de faux positifs. • Graphiques: ROC, scores dans le temps.", s_p))
    flow.append(Paragraph("Fichiers:", s_h))
    flow.append(Paragraph("firewall_anomaly/evaluation/metrics.py:6 — Calcul des métriques.", s_p))
    flow.append(Paragraph("firewall_anomaly/visualization/plots.py:3 — ROC et séries temporelles.", s_p))

    flow.append(PageBreak())
    flow.append(Paragraph("G. CLI et Démos", s_h))
    flow.append(Paragraph("• Modes batch et stream. • Fichiers d’exemples.", s_p))
    flow.append(Paragraph("Fichiers:", s_h))
    flow.append(Paragraph("firewall_anomaly/cli.py:31 — Batch; :55 — Stream; :73 — main/args.", s_p))
    flow.append(Paragraph("samples/cisco_asa.log; samples/palo_alto.log; samples/fortinet.log — Jeux d’exemples.", s_p))

    flow.append(Spacer(1, 10))
    flow.append(Paragraph("H. Backend API (Node/Express)", s_h))
    flow.append(Paragraph("• Endpoints REST sécurisés (JWT). • Mode mock ou PostgreSQL. • Export CSV.", s_p))
    flow.append(Paragraph("Fichiers:", s_h))
    flow.append(Paragraph("web/backend/src/index.ts:1 — Initialisation serveur, middlewares, routes.", s_p))
    flow.append(Paragraph("web/backend/src/config.ts:1 — Configuration (PORT, JWT_SECRET, DATABASE_URL, etc.).", s_p))
    flow.append(Paragraph("web/backend/src/db.ts:1 — Connexion et création des tables (sources, results, recommendations).", s_p))
    flow.append(Paragraph("web/backend/src/middleware/auth.ts:1 — Vérification JWT (Bearer token).", s_p))
    flow.append(Paragraph("web/backend/src/routes/auth.ts:1 — POST /api/login.", s_p))
    flow.append(Paragraph("web/backend/src/routes/sources.ts:1 — GET /api/sources (métadonnées, fiabilité, fréquence, last_update, lineage).", s_p))
    flow.append(Paragraph("web/backend/src/routes/results.ts:1 — GET /api/results (filtres/tri), GET /api/metrics.", s_p))
    flow.append(Paragraph("web/backend/src/routes/recommendations.ts:1 — GET /api/recommendations, POST status.", s_p))
    flow.append(Paragraph("web/backend/src/routes/export.ts:1 — GET /api/export/results.csv.", s_p))
    flow.append(Paragraph("web/backend/src/refresh.ts:1 — Boucle de rafraîchissement (last_update).", s_p))

    flow.append(Spacer(1, 10))
    flow.append(Paragraph("I. Frontend (React/TypeScript + Chart.js)", s_h))
    flow.append(Paragraph("• Dashboard interactif: graphiques, filtres/tri, métadonnées des sources, recommandations actionnables, export.", s_p))
    flow.append(Paragraph("Fichiers:", s_h))
    flow.append(Paragraph("web/frontend/src/api.ts:1 — Client Axios, injection du JWT.", s_p))
    flow.append(Paragraph("web/frontend/src/App.tsx:1 — Routage, redirection login.", s_p))
    flow.append(Paragraph("web/frontend/src/pages/Login.tsx:1 — Authentification, récupération du token.", s_p))
    flow.append(Paragraph("web/frontend/src/pages/Dashboard.tsx:1 — Tableau de bord (charts, métriques, filtres, sources, recommandations, export).", s_p))
    flow.append(Paragraph("web/frontend/index.html:1; vite.config.ts:1; tsconfig.json:1 — Configuration du frontend.", s_p))

    flow.append(Spacer(1, 10))
    flow.append(Paragraph("J. Sécurité et Conformité", s_h))
    flow.append(Paragraph("• Auth JWT, Helmet, secrets via variables d’environnement; pas de logs de données sensibles.", s_p))

    flow.append(Spacer(1, 10))
    flow.append(Paragraph("K. Déploiement et Exploitation", s_h))
    flow.append(Paragraph("• Modes batch/stream côté Python; API Node en mock ou PostgreSQL; export CSV; supervision et rafraîchissement.", s_p))

    flow.append(Spacer(1, 10))
    flow.append(Paragraph("L. Étapes de Mise en Œuvre (ordre recommandé)", s_h))
    flow.append(Paragraph("1) Installer Python et dépendances (pandas, numpy, scikit-learn, matplotlib).", s_p))
    flow.append(Paragraph("2) Tester les parsers et la CLI avec `samples/`.", s_p))
    flow.append(Paragraph("3) Installer Node, lancer backend en mock (POST /api/login).", s_p))
    flow.append(Paragraph("4) Lancer le frontend (VITE_API_URL vers l’API).", s_p))
    flow.append(Paragraph("5) Configurer PostgreSQL (DATABASE_URL), alimenter `results`/`sources` depuis le pipeline Python.", s_p))
    flow.append(Paragraph("6) Affiner modèles/règles et visualisations, mettre en place exports et supervision.", s_p))

    flow.append(PageBreak())
    flow.append(Paragraph("M. Références de Schéma et API", s_h))
    flow.append(Paragraph("docs/schema.md:1 — Schéma des données normalisées.", s_p))
    flow.append(Paragraph("docs/api.md:1 — Vue d’ensemble des APIs Python et Web.", s_p))

    doc.build(flow)

if __name__ == "__main__":
    build_pdf("docs/Guide_Complet_Projet_Firewall.pdf")