# app.py
import streamlit as st

st.set_page_config(page_title="Copilote Projet", layout="centered")

st.title("Copilote pour Projets Entrepreneuriaux et Associatifs")
st.write("Cliquez sur une catégorie pour voir les besoins détaillés.")

# Dictionnaire des catégories et besoins
besoins = {
    "1️⃣ Besoins financiers": [
        "Financer temporairement mon projet",
        "Renforcer ma trésorerie pour sécuriser le fonctionnement du projet",
        "Accéder à des ressources matérielles ou logistiques gratuites ou à faible coût",
        "Réduire mes coûts opérationnels et optimiser mes dépenses",
        "Obtenir un financement stratégique pour développer ou scaler mon projet"
    ],
    "2️⃣ Besoins stratégiques / organisationnels": [
        "Clarifier et valider mon modèle économique",
        "Pivoter ou ajuster ma stratégie pour atteindre mes objectifs",
        "Choisir la structure juridique adaptée (SAS, SCOP, association, SCI…)",
        "Prioriser les actions à forte valeur",
        "Structurer l’organisation et les processus internes du projet"
    ],
    "3️⃣ Besoins opérationnels / gestion": [
        "Accéder à des outils et méthodes pour mieux gérer le projet",
        "Automatiser ou simplifier des tâches récurrentes",
        "Suivre et mesurer l’avancement et la performance",
        "Obtenir des compétences ponctuelles externes (freelances, experts)",
        "Développer les compétences des membres de l’équipe ou salariés (marketing, gestion, technique…)"
    ],
    "4️⃣ Besoins humains / réseau": [
        "Trouver des partenaires ou collaborateurs fiables pour avancer",
        "Accéder à des mentors ou experts pour obtenir des conseils stratégiques",
        "Développer mon réseau professionnel et sectoriel",
        "Mobiliser et impliquer la communauté autour du projet",
        "Recevoir un soutien moral et des retours constructifs"
    ],
    "5️⃣ Besoins de visibilité / communication": [
        "Rendre mon projet visible auprès du public ou des clients",
        "Communiquer efficacement sur le projet (pitch, storytelling)",
        "Attirer des participants, clients ou usagers",
        "Créer une identité de marque ou projet reconnue",
        "Diffuser les résultats et l’impact du projet"
    ],
    "6️⃣ Besoins d’apprentissage / expertise": [
        "Comprendre les concepts et méthodologies liés au projet",
        "Acquérir des compétences techniques (tech, design, marketing…)",
        "Suivre des formations adaptées au contexte du projet",
        "Expérimenter et apprendre par la pratique",
        "Capitaliser sur les erreurs et retours d’expérience pour progresser"
    ],
    "7️⃣ Besoins de légitimité / validation": [
        "Obtenir des labels, certifications ou accréditations pour le projet",
        "Valider le projet auprès d’un public ou d’experts",
        "Renforcer la crédibilité vis-à-vis de partenaires ou financeurs",
        "Démontrer l’impact et l’efficacité du projet",
        "Recevoir une reconnaissance qui légitime mes décisions"
    ]
}

# Affichage interactif
for categorie, items in besoins.items():
    with st.expander(categorie):
        for item in items:
            st.write(f"- {item}")
