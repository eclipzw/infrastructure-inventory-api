# Infrastructure Inventory API

API REST permettant de gérer un inventaire de machines avec Python, FastAPI et PostgreSQL.

Chaque machine possède un nom, une adresse IP, un système d'exploitation et un statut renseigné dans l'inventaire.

## Démarrer l'application

Copier .env.example dans .env et choisir un mot de passe PostgreSQL avant le premier démarrage.

    docker compose up -d --build

La documentation Swagger est accessible sur http://127.0.0.1:8082/docs

## Exemple

Une machine peut être ajoutée avec la route POST /machines :

    {
        "name": "debian-test",
        "ip_address": "192.0.2.10",
        "os_name": "Debian 13",
        "status": "online"
    }

L'API permet ensuite de consulter, modifier et supprimer cette machine.

Les contraintes SQL et la validation Python permettent de gérer les doublons et les données invalides.

## Tests d'intégration

    python -m unittest discover -s tests -v

Les cinq tests sont exécutés automatiquement avec GitHub Actions.

Cette API est destinée à une utilisation locale et ne dispose pas d'authentification.
