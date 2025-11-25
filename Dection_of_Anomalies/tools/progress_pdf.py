from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.units import mm
from datetime import datetime

def build_pdf(path: str):
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=20*mm, rightMargin=20*mm, topMargin=20*mm, bottomMargin=20*mm)
    s_title = styles["Title"]
    s_h = styles["Heading2"]
    s_p = styles["BodyText"]
    flow = []
    flow.append(Paragraph("État d’avancement du projet (70%)", s_title))
    flow.append(Spacer(1, 8))
    flow.append(Paragraph(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}", s_p))
    flow.append(Spacer(1, 12))
    flow.append(Paragraph("Résumé", s_h))
    flow.append(Paragraph("Le projet \"Firewall Log Analysis\" est réalisé à environ 70%. Les pipelines de collecte, parsing, prétraitement et détection d’anomalies sont opérationnels en Python. Une interface web complète (backend Express, frontend React/TypeScript avec Chart.js) est en place en mode démo (mock), avec authentification JWT et exports.", s_p))
    flow.append(Spacer(1, 8))
    flow.append(Paragraph("Livrables réalisés", s_h))
    flow.append(Paragraph("• Package Python structuré: collectors, parsers (Cisco ASA, Palo Alto, Fortinet), preprocessing, models (Isolation Forest, OneClassSVM, Autoencoder), règles, évaluation, visualisation.", s_p))
    flow.append(Paragraph("• CLI batch/stream: lecture de logs, normalisation, features, scoring modèles + règles.", s_p))
    flow.append(Paragraph("• Jeux d’exemples de logs et tests unitaires pour les composants critiques.", s_p))
    flow.append(Paragraph("• Backend Node.js/Express: endpoints sécurisés (JWT), mock mode, sources, résultats, métriques, recommandations, export CSV.", s_p))
    flow.append(Paragraph("• Frontend React/TS: tableau de bord avec graphiques Chart.js, filtres/tri, métadonnées de sources, recommandations actionnables, export.", s_p))
    flow.append(Spacer(1, 8))
    flow.append(Paragraph("Points en cours / à finaliser", s_h))
    flow.append(Paragraph("• Intégration PostgreSQL complète: ingestion des sorties Python dans les tables `results` et `sources`.", s_p))
    flow.append(Paragraph("• Durcissement parsing: formats d’horodatage spécifiques par fournisseur, gestion avancée des anomalies de format.", s_p))
    flow.append(Paragraph("• Rafraîchissement automatisé côté backend: planification et supervision, gestion des erreurs et reprise.", s_p))
    flow.append(Paragraph("• Tableaux et graphiques additionnels: comparaisons ROC multi-modèles, précision/rappel par source.", s_p))
    flow.append(Paragraph("• CI/CD et packaging: scripts de déploiement, conteneurisation, configuration sécurisée des secrets.", s_p))
    flow.append(Spacer(1, 8))
    flow.append(Paragraph("Risques et mitigations", s_h))
    flow.append(Paragraph("• Hétérogénéité des formats de logs: atténuée par des parsers dédiés et la normalisation stricte.", s_p))
    flow.append(Paragraph("• Faux positifs des modèles: calibrage via seuils, règles baselines et métriques de contrôle.", s_p))
    flow.append(Paragraph("• Sensibilité des données: JWT, Helmet, secrets via variables d’environnement, minimisation des logs sensibles.", s_p))
    flow.append(Spacer(1, 8))
    flow.append(Paragraph("Prochaines étapes (30% restant)", s_h))
    flow.append(Paragraph("• Relier le pipeline Python au PostgreSQL et afficher les données en temps réel dans le dashboard.", s_p))
    flow.append(Paragraph("• Ajouter des fonctionnalités de tri/filtre avancés et des vues par plage temporelle.", s_p))
    flow.append(Paragraph("• Mettre en place des exports supplémentaires (JSON, PDF de rapports).", s_p))
    flow.append(Paragraph("• Intégrer l’alerting (webhooks/email) et la traçabilité utilisateur.", s_p))
    flow.append(Spacer(1, 8))
    flow.append(Paragraph("Indicateurs", s_h))
    flow.append(Paragraph("• Taux de détection et faux positifs disponibles dans les métriques; visualisations et exports fonctionnels.", s_p))
    flow.append(Paragraph("• Authentification, sécurité HTTP et logs applicatifs opérationnels.", s_p))
    doc.build(flow)

if __name__ == "__main__":
    build_pdf("docs/Etat_d_avancement_70.pdf")