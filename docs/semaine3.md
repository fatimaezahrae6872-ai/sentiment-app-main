# Semaine 3 : l'API, notes du binôme

## 1. Pourquoi l'API refuse-t-elle de démarrer sans `models/sentiment.joblib`, plutôt que de démarrer et de répondre 503 ?

Lors de l'essai du contrôle T20, enlever temporairement le fichier `models/sentiment.joblib` déclenche une exception `FileNotFoundError` dès l'exécution du gestionnaire de contexte `lifespan` dans `api/main.py`, provoquant l'interruption immédiate du processus (`Application startup failed`).

Ce comportement illustre le principe de conception *fail-fast* : un microservice dédié à l'inférence n'a aucune utilité opérationnelle sans son modèle. Refuser de démarrer permet aux mécanismes d'orchestration (Docker, Kubernetes, superviseurs de processus) de constater immédiatement l'anomalie au déploiement et de ne pas router de trafic vers un conteneur défaillant. La réponse HTTP 503 reste réservée au cas où le modèle deviendrait temporairement indisponible en cours de fonctionnement après le démarrage initial.

## 2. Un texte vide est refusé deux fois : par Pydantic, puis par `predict()`. Est-ce redondant ?

Cette vérification à deux niveaux n'est pas une duplication inutile, mais une mise en œuvre du principe de défense en profondeur :

- **Au niveau HTTP (Pydantic, `api/schemas.py`)** : la validation protège l'API contre des requêtes mal formées dès l'entrée réseau, rejetant les données invalides avec un code d'état HTTP 422 et un message d'erreur structuré sans consommer de ressources machine.
- **Au niveau métier (`src/predict.py`)** : la fonction `predict()` doit être robuste par elle-même, car elle peut être réutilisée hors du contexte de l'API (en ligne de commande via `python src/predict.py`, dans des scripts de traitement par lots ou dans des notebooks).

Lors des essais de l'API, nous avons d'ailleurs constaté qu'un texte constitué uniquement d'espaces (`"   "`) passait le filtre initial `min_length=1` de Pydantic et n'était arrêté que par `predict()`, produisant une chaîne simple au lieu du format standardisé FastAPI. L'ajout du `field_validator` au TP4 unifie ce comportement dès le schéma d'entrée.
