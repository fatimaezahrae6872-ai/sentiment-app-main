# Guide d'utilisation et d'installation : `sentiment-app`

Ce document récapitule toutes les étapes pour installer, personnaliser, exécuter, tester et pousser le projet **sentiment-app** (TP1 à TP5).

---

## 1. Prérequis

- **Python** : Version 3.10, 3.11 (recommandée par le cours) ou 3.13.
- **Git** : Installé sur la machine.
- **Terminal** : PowerShell (Windows), Bash (Linux/macOS) ou Git Bash.

---

## 2. Installation de l'environnement

Ouvrez un terminal dans le dossier `sentiment-app` :

### Étape 2.1 : Créer l'environnement virtuel
```powershell
# Windows
python -m venv .venv

# Linux / macOS
python3 -m venv .venv
```

### Étape 2.2 : Activer l'environnement virtuel
```powershell
# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Windows (Command Prompt - cmd)
.venv\Scripts\activate.bat

# Linux / macOS (Bash / Zsh)
source .venv/bin/activate
```
*(L'invite de commande doit maintenant afficher `(.venv)` au début de la ligne).*

### Étape 2.3 : Installer les dépendances
```powershell
pip install --upgrade pip
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

---

## 3. Où renseigner vos noms et identifiants

Des espaces réservés propres (`Étudiant A`, `Étudiant B`, `@etudiant-a`, `@etudiant-b`) ont été placés par défaut. Voici où les personnaliser :

### Fichier 1 : `README.md`
Ouvrez [README.md](README.md) et descendez à la section **`## Membres du binôme`** (vers la ligne 72) :
```markdown
| Rôle | Nom | Identifiant GitHub | Travail de la semaine 1 |
| --- | --- | --- | --- |
| Membre A | [Votre Prénom NOM] | @[VotreCompteGitHub] | Cadrage cas 1 et 3, configuration de l'environnement, structure du projet |
| Membre B | [Prénom NOM Binôme] | @[CompteGitHubBinôme] | Cadrage cas 2, revue des fiches, tests de l'environnement |
```

### Fichier 2 : `docs/journal-tp1-tp5.md`
Ouvrez [docs/journal-tp1-tp5.md](docs/journal-tp1-tp5.md) et mettez à jour l'en-tête (vers les lignes 5 à 10) :
```markdown
| | Membre A | Membre B |
| --- | --- | --- |
| Nom | [Votre Prénom NOM] | [Prénom NOM Binôme] |
| Compte GitHub | @[VotreCompteGitHub] | @[CompteGitHubBinôme] |

**Dépôt** : https://github.com/[VotreCompteGitHub]/sentiment-app
```

---

## 4. Configuration Git & Premier Push sur GitHub

Le dépôt Git local est déjà initialisé avec l'historique complet des 5 TP (8 commits alternés entre les deux membres).

### Étape 4.1 : Créer le dépôt distant sur GitHub
1. Connectez-vous sur [GitHub](https://github.com).
2. Créez un **nouveau dépôt privé** nommé `sentiment-app`.
3. **Ne cochez pas** l'ajout de README, de .gitignore ou de licence (le dépôt doit être complètement vide).
4. *(Recommandé par l'enseignant)* : Dans *Settings > Collaborators > Add people*, invitez votre binôme ainsi que l'enseignant (`Larhlimiabd-ai`).

### Étape 4.2 : Lier et pousser le projet
Depuis le dossier `sentiment-app` :
```powershell
# 1. Configurer localement votre identité Git (dans ce dépôt uniquement)
git config user.name "Votre Nom"
git config user.email "votre.email@example.com"

# 2. Lier le dépôt distant (remplacez <VotreCompteGitHub> par votre identifiant)
git remote add origin https://github.com/<VotreCompteGitHub>/sentiment-app.git

# 3. Pousser la branche principale vers GitHub
git push -u origin main
```

*(Si vous souhaitez pousser une modification sur le README ou le journal avant le push :)*
```powershell
git add README.md docs/journal-tp1-tp5.md
git commit -m "README : mise a jour des membres du binome"
git push -u origin main
```

---

## 5. Entraîner et régénérer le modèle

Le fichier de modèle binaire (`models/sentiment.joblib`) et les avis bruts (`data/demo_reviews.csv`) ne sont **jamais versionnés dans Git** (exclus via `.gitignore`).

Pour générer les données et réentraîner le modèle localement :
```powershell
# 1. Générer le jeu de données de démonstration (290 avis)
python src/make_demo.py

# 2. Entraîner le pipeline et sauvegarder models/sentiment.joblib et models/metrics.json
python src/train.py

# 3. Évaluer le modèle et afficher la matrice de confusion
python src/evaluate.py
```

---

## 6. Lancer l'application (API et Interface Web)

L'application est composée de deux services distincts qui tournent en parallèle :

### Service 1 : L'API FastAPI (Backend)
Dans un premier terminal (avec `.venv` activé) :
```powershell
uvicorn api.main:app --reload
```
- **Adresse API** : `http://localhost:8000`
- **Documentation Swagger interactive** : `http://localhost:8000/docs`
- **Point de contrôle de santé** : `http://localhost:8000/health`

### Service 2 : L'interface Streamlit (Frontend)
Dans un **deuxième terminal** (avec `.venv` activé) :
```powershell
streamlit run ui/app.py
```
- **Adresse de la page web** : `http://localhost:8501`
- L'interface propose deux onglets :
  1. **Un avis** : saisie manuelle d'un avis client avec affichage du verdict (positif, négatif ou abstention `INDETERMINE`).
  2. **Un fichier d'avis** : téléversement d'un fichier CSV (par exemple `data/avis_exemple.csv`) avec classification par lot et bouton de téléchargement des résultats.

---

## 7. Commandes de tests et de contrôle qualité

Toutes les commandes attendues lors de l'évaluation :

| Commande | Objectif | Résultat attendu |
| :--- | :--- | :--- |
| `python scripts/check_setup.py` | Diagnostic de l'environnement, des dossiers et de Git | `0 erreur(s)` |
| `pytest -q` | Lancer la suite complète des 97 tests | **`95 passed, 2 xfailed`** (0 failed) |
| `pytest -q --cov=api --cov-fail-under=95` | Mesurer la couverture de code du dossier `api/` | **`100%`** (`Total coverage: 100.00%`) |
| `ruff check .` | Linter statique de code Python | `All checks passed!` |
| `mypy api` | Vérification stricte des types | `Success: no issues found in 4 source files` |
| `python src/courbe_seuil.py` | Tableau du compromis seuil / abstention / erreurs | Tableau de seuils (seuil retenu : 0.60) |
| `python src/bilan_jeu_or.py` | Évaluation des 20 avis de référence | `Bilan sur 20 avis : abstention 3, erreur 2, juste 15` |
| `pre-commit install` | Installer le hook Git de pré-commit | `pre-commit installed at .git/hooks/pre-commit` |

---

## 8. Structure des fichiers utiles

```text
sentiment-app/
├── api/                  # API REST FastAPI
│   ├── main.py           # Endpoints /health et /predict
│   ├── model.py          # Enveloppe du modèle et gestion du seuil d'abstention
│   └── schemas.py        # Schémas Pydantic et validation stricte des entrées
├── ui/                   # Interface utilisateur Streamlit
│   ├── app.py            # Page web Streamlit
│   └── client.py         # Client HTTP découplé communiquant avec l'API
├── src/                  # Scripts de Machine Learning (TP2 & TP4)
│   ├── make_demo.py      # Génération du jeu de démo
│   ├── train.py          # Entraînement et sérialisation
│   ├── evaluate.py       # Matrice de confusion et analyse d'erreurs
│   ├── courbe_seuil.py   # Calcul de la courbe d'abstention
│   └── bilan_jeu_or.py   # Évaluation sur le jeu d'or
├── data/                 # Données (avis d'exemples, jeu d'or)
├── models/               # Métriques versionnées (metrics.json)
├── tests/                # 97 tests automatisés (API, client, interface, limites, jeu d'or, etc.)
├── docs/                 # Fiches de cadrage et comptes rendus
│   ├── cadrage/          # 3 fiches de cadrage validées (cas 1, 2, 3)
│   ├── semaine2.md       # Analyse du modèle et des avis mitigés
│   ├── semaine3.md       # Notes sur l'API FastAPI
│   ├── semaine4.md       # Notes sur la qualité, limites et abstention
│   ├── semaine5.md       # Notes sur l'interface Streamlit
│   └── journal-tp1-tp5.md # Journal de bord complet (T0 à T34)
├── requirements.txt      # Dépendances applicatives
├── requirements-dev.txt  # Dépendances de test et qualité (TP4)
└── use.md                # Le présent guide d'utilisation
```
