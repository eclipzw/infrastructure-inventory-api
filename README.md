# Infrastructure Inventory API

J'ai créé cette API pour apprendre à développer un backend connecté à une base de données.

## Fonctionnement

L'application permet de gérer un inventaire de machines avec leur nom, leur adresse IP, leur système d'exploitation et leur statut.

Les données sont enregistrées dans PostgreSQL.

## Technologies utilisées

- Python
- FastAPI
- PostgreSQL
- Docker Compose
- GitHub Actions

## Installation

Copier le fichier .env.example dans un fichier .env et choisir un mot de passe pour PostgreSQL avant le premier démarrage.

    docker compose up -d --build

La documentation de l'API est disponible sur http://127.0.0.1:8082/docs

## Routes de l'API

| Méthode | Route | Fonction |
|---|---|---|
| GET | /health | Vérifier le service |
| GET | /machines | Lister les machines |
| GET | /machines/{id} | Consulter une machine |
| POST | /machines | Ajouter une machine |
| PUT | /machines/{id} | Modifier une machine |
| DELETE | /machines/{id} | Supprimer une machine |

## Tests

J'ai testé les opérations CRUD, la validation des adresses IP et la gestion des doublons.

    python -m unittest discover -s tests -v

## Ce que j'ai appris

Ce projet m'a permis de mieux comprendre les API REST, les requêtes SQL, la validation des données et la communication entre plusieurs conteneurs.

L'API est destinée à un environnement local de test et ne dispose pas d'authentification.
