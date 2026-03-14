# 🏔️ Cairn

> **Planifie tes menus et ta logistique de trek**

Cairn est un assistant web de préparation de treks multi-jours en autonomie. Il aide les randonneurs à construire des plans de menus adaptés à leur itinéraire, à leurs préférences alimentaires et à leur objectif de poids — via un chat conversationnel propulsé par Claude (Anthropic).

---

## Fonctionnalités

### MVP
- **Chat conversationnel** : planification des menus via un assistant IA (Claude), avec prise en compte des préférences alimentaires, des contraintes de cuisson, du dénivelé et du poids cible
- **Gestion des treks** : création et sauvegarde des treks passés et à venir
- **Plan de menus complet** : petit-déjeuner, encas, déjeuner, dîner — avec grammages et calories par jour
- **Liste de courses consolidée** par catégorie
- **Suivi du poids total** et des calories du trek

### Post-MVP *(prévu)*
- Export PDF du plan complet
- Infos terrain en temps réel (météo, points d'eau, refuges, conditions)
- Suggestions intelligentes de contraintes de cuisson selon le parcours
- Bibliothèque de recettes personnelles
- Application mobile

---

## Stack technique

| Couche | Technologie |
|---|---|
| Backend | Python / Django |
| Frontend | Django Templates + HTMX + Alpine.js + TailwindCSS |
| LLM | API Anthropic (Claude) — streaming via SSE |
| Base de données | PostgreSQL (prod) |

Pas de framework JS lourd (pas de React, Vue ou Angular).

---

## Architecture du projet

```
cairn/
├── cairn/                  # Settings Django, urls racine
├── treks/                  # App : gestion des treks et menus
│   ├── models.py           
│   ├── views.py
│   └── templates/treks/
├── chat/                   # App : interface conversationnelle
│   ├── views.py            # Endpoint SSE pour le streaming LLM
│   └── templates/chat/
├── users/                  # App : auth + profil utilisateur
│   ├── models.py           
│   └── templates/users/
├── static/
└── manage.py
```

---

## Installation

### Prérequis
- Python 3.11+
- Une clé API Anthropic

### Mise en place

```bash
git clone https://github.com/ton-username/cairn.git
cd cairn

poetry install

cp .env.example .env
# Renseigner ANTHROPIC_API_KEY et SECRET_KEY dans .env

poetry manage.py migrate
poetry manage.py runserver
```

---

## Licence

Projet personnel — tous droits réservés.
