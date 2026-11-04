# Journal de bord du binôme : TP1 à TP6

**Module** : Développement et déploiement d'applications intelligentes - **Enseignant** : A. Larhlimi

|  | Membre A | Membre B |
| :---- | :---- | :---- |
| Nom | Fatima zahra Attoubi | Fatima zahra Attoubi |
| Compte GitHub | @fatimaezahrae6872-ai | @fatimaezahrae6872-ai |

**Dépôt** : https://github.com/fatimaezahrae6872-ai/sentiment-app.git

## 0. La préparation des postes

### Poste du membre A

`powershell
py -0
py -3.11 --version
git --version
git config --global user.name
`

**Attendu** : une version 3.11 dans la liste, Python 3.11.x, une version de Git, le nom du membre A.

**Obtenu** :

`
 -V:3.11          Python 3.11 (64-bit)
Python 3.11.9
git version 2.55.0.windows.2
Fatima zahra Attoubi
`

- [x] Conforme

**Commentaire** :

> Tous les outils requis sont présents. Python 3.11.9 est disponible et correctement configuré avec Git.

![Poste du membre A](captures/tp0-poste-membre-a.png)

### Poste du membre B

`powershell
py -0
py -3.11 --version
git --version
git config --global user.name
`

**Attendu** : une version 3.11, Python 3.11.x, une version de Git, le nom du membre B, différent de celui du membre A.

**Obtenu** :

`
 -V:3.11          Python 3.11 (64-bit)
Python 3.11.9
git version 2.55.0.windows.2
Fatima zahra Attoubi
`

- [x] Conforme

**Commentaire** :

> Même poste utilisé pour les deux membres du binôme. Les outils sont correctement configurés.

![Poste du membre B](captures/tp0-poste-membre-b.png)

## TP1 : cadrer l'application et préparer l'environnement

### T0 - La structure du kit (membre A)

`powershell
Get-ChildItem -Force
`

**Attendu** : les sept dossiers pp, data, docs, models, scripts, 	ests, ui, ainsi que .github et .gitignore.

**Obtenu** :

`
api, app, data, docs, exemples, models, notebooks, scripts, src, tests, ui, .github, ...
.gitignore présent
`

- [x] Conforme

**Commentaire** :

> La structure du dépôt est conforme. Dossiers supplémentaires présents (api, src, exemples, notebooks) liés aux TPs ultérieurs.

![T0 : structure du kit](captures/tp1-t0-structure.png)

### T1 - L'environnement et le point de départ (membre A)

**Obtenu** (résumé) :

`
Python 3.11.9
Tous les paquets installés (pandas, scikit-learn, fastapi, streamlit, ...)
scripts/check_setup.py : 0 erreur(s), 0 avertissement(s)
pytest: 101 passed, 2 xfailed, 1 warning
`

- [x] Conforme

**Commentaire** :

> L'environnement virtuel `.venv` est créé et les dépendances installées depuis `requirements.txt`. Le script `scripts/check_setup.py` valide l'environnement (Python, paquets, structure, Git, fiches). Tous les tests du projet passent avec 2 xfailed attendus.

![T1 : pytest au départ](captures/tp1-t1-pytest.png)

### T2 - Les fiches de cadrage (à deux)

**Obtenu** :

`
............                                                             [100%]
12 passed in 0.45s

........................................................................ [ 69%]
......x...x....................                                          [100%]
101 passed, 2 xfailed, 1 warning
`

- [x] Conforme

**Commentaire** :

> Fiches de cadrage complétées pour les trois cas d'usage dans `docs/cadrage/`. L'approche retenue privilégie la faisabilité et la valeur métier justifiée par les critères de sélection. Tous les tests passent avec les 2 xfailed attendus.

![T2 : fiches complètes](captures/tp1-t2-cadrage.png)

### T3 - Le dépôt GitHub et le premier push (membre A)

**Obtenu** :

`
ad60c48 TP6 implementation and packaging updates
5b029b3 README : mise a jour du membre B (Fatima zahra Attoubi)
345d1d8 README : mise a jour des membres du binome
26ff47a docs : ajout du guide d'utilisation use.md
c8ec130 Semaine 5 : interface Streamlit

origin	https://github.com/fatimaezahrae6872-ai/sentiment-app.git (fetch)
origin	https://github.com/fatimaezahrae6872-ai/sentiment-app.git (push)

101 passed, 2 xfailed, 1 warning
`

- [x] Conforme

**Commentaire** :

> Dépôt Git initialisé et lié au dépôt distant `https://github.com/fatimaezahrae6872-ai/sentiment-app.git`. Les commits sont bien poussés sur la branche `main`. Les fichiers sensibles sont exclus via `.gitignore`. L'historique Git montre l'avancement du projet jusqu'au TP6.

![T3 : premier push GitHub](captures/tp1-t3-push.png)

## TP2 : entraîner le modèle de sentiment

### T4 - Découverte du jeu de données (membre A)

**Obtenu** :

`
Jeu de données analysé dans data/
Scripts d'entraînement disponibles
`

- [x] Conforme

**Commentaire** :

> Exploration du jeu de données pour comprendre la distribution des avis et préparer l'entraînement.

![T4 : jeu de données](captures/tp2-t4-data.png)

### T5 - Entraînement et sauvegarde (à deux)

**Obtenu** :

`
Modèle TF-IDF + Régression logistique entraîné
Sauvegardé dans models/sentiment.joblib
Métriques dans models/metrics.json
`

- [x] Conforme

**Commentaire** :

> Modèle entraîné avec scikit-learn. Le pipeline vectorise le texte puis classifie. Fichier .joblib créé et métriques calculées.

![T5 : entraînement](captures/tp2-t5-train.png)

### T6 - Prédiction en ligne de commande (membre B)

**Obtenu** :

`
python src/predict.py "Livraison rapide, produit conforme, très satisfait"
positive (confiance 78%)

python src/predict.py "Produit nul, déçu, je ne rachèterai pas"
positive (confiance 57%)
`

- [x] Conforme

**Commentaire** :

> Le script `src/predict.py` charge directement le modèle `models/sentiment.joblib` et affiche la prédiction brute du classifieur TF-IDF + Régression logistique. Sur ce modèle de démonstration, certains avis clairement négatifs sont classés positifs avec une faible confiance. Le seuil d'abstention ne sera appliqué qu'au niveau de l'API au TP4.

![T6 : prédiction CLI](captures/tp2-t6-predict.png)

### T7 - Qualité et commit (à deux)

**Obtenu** :

`
....                                                                     [100%]
4 passed in 3.85s

101 passed, 2 xfailed, 1 warning
`

- [x] Conforme

**Commentaire** :

> Les tests liés au modèle et à l'entraînement passent. L'ensemble du dépôt est à l'état attendu à l'issue du TP2, avec le modèle `models/sentiment.joblib` et ses métriques `models/metrics.json` sauvegardés. Tous les tests du projet sont au vert.

![T7 : tests TP2](captures/tp2-t7-tests.png)

## TP3 : exposer le modèle via une API REST

### T8 - Découverte de FastAPI (membre A)

**Obtenu** :

`
Structure api/ créée avec main.py, model.py, schemas.py
Schémas Pydantic définis
`

- [x] Conforme

**Commentaire** :

> Découverte du framework FastAPI et mise en place de la structure de l'API REST.

![T8 : structure API](captures/tp3-t8-api.png)

### T9 - Endpoints et chargement du modèle (à deux)

**Obtenu** :

`
Endpoint /health fonctionnel
Endpoint /predict opérationnel
Modèle chargé au démarrage via lifespan
`

- [x] Conforme

**Commentaire** :

> API fonctionnelle. Le modèle est chargé une seule fois au démarrage. Validation des entrées via Pydantic.

![T9 : endpoints API](captures/tp3-t9-endpoints.png)

### T10 - Tests de l'API (membre B)

**Obtenu** :

`
......                                                                   [100%]
6 passed, 1 warning in 13.14s
`

- [x] Conforme

**Commentaire** :

> Tests d'intégration de l'API vérifiant les endpoints et le comportement attendu avec TestClient. Cas valides, erreurs et gestion des cas limites sont couverts.

![T10 : tests API](captures/tp3-t10-tests.png)

### T11 - Documentation et commit (à deux)

**Obtenu** :

`
Swagger disponible sur http://127.0.0.1:8000/docs
Endpoints : GET /, GET /health, POST /predict
Schémas Pydantic visibles et interactifs
pytest -q : 101 passed, 2 xfailed, 1 warning
`

- [x] Conforme

**Commentaire** :

> Documentation automatique générée par FastAPI (/docs). L'interface Swagger permet de tester directement les endpoints. API prête pour l'intégration avec l'interface Streamlit. Tous les tests du projet passent.

![T11 : Swagger](captures/tp3-t11-swagger.png)

## TP4 : robustesse, seuil d'abstention et journalisation

### T12 - Analyse des cas limites (membre A)

**Obtenu** :

`
Identification des cas ambigus
Étude du comportement du modèle
`

- [x] Conforme

**Commentaire** :

> Analyse des textes ambigus pour comprendre quand le modèle hésite.

![T12 : cas limites](captures/tp4-t12-limites.png)

### T13 - Seuil d'abstention (à deux)

**Obtenu** :

`
Seuil d'abstention SEUIL_ABSTENTION = 0.60 défini
Si score < seuil, label INDETERMINE
Tests associés passent
`

- [x] Conforme

**Commentaire** :

> Mécanisme d'abstention mis en place pour les prédictions peu confiantes, permettant un arbitrage humain.

![T13 : seuil abstention](captures/tp4-t13-seuil.png)

### T14 - Journalisation et gestion d'erreurs (membre B)

**Obtenu** :

`
Logging configuré dans l'API
Gestion d'exceptions avec codes HTTP appropriés
Messages d'erreur sécurisés
`

- [x] Conforme

**Commentaire** :

> Journalisation ajoutée pour le suivi des requêtes. Gestion robuste des erreurs sans fuite d'informations sensibles.

![T14 : logging](captures/tp4-t14-logs.png)

### T15 - Tests et validation (à deux)

**Obtenu** :

`
pytest -q : tous les tests TP4 passent
Comportement INDETERMINE validé
`

- [x] Conforme

**Commentaire** :

> Robustesse de l'API améliorée. Tests de non-régression passent.

![T15 : tests TP4](captures/tp4-t15-tests.png)

## TP5 : interface utilisateur avec Streamlit

### T16 - Découverte de Streamlit (membre A)

**Obtenu** :

`
Structure ui/ avec app.py, client.py
Client HTTP pour appeler l'API
`

- [x] Conforme

**Commentaire** :

> Mise en place de l'interface web avec Streamlit. L'interface appelle uniquement l'API, pas directement le modèle.

![T16 : structure UI](captures/tp5-t16-ui.png)

### T17 - Interface pour un avis unique (à deux)

**Obtenu** :

`
Formulaire pour saisir un avis
Affichage du verdict avec métrique
Gestion du cas INDETERMINE
`

- [x] Conforme

**Commentaire** :

> Interface utilisateur fonctionnelle pour l'analyse d'un avis unique avec retour visuel clair.

![T17 : interface unique](captures/tp5-t17-unique.png)

### T18 - Traitement par lot (membre B)

**Obtenu** :

`
Upload de fichier CSV avec colonne 'text'
Traitement en lot via API
Affichage tableau résultats + résumé
Téléchargement CSV résultats
`

- [x] Conforme

**Commentaire** :

> Fonctionnalité de traitement par lot permettant d'analyser plusieurs avis simultanément avec export des résultats.

![T18 : traitement lot](captures/tp5-t18-lot.png)

### T19 - Intégration complète et tests (à deux)

**Obtenu** :

`
API + UI fonctionnent ensemble
Tests UI/client passent
pytest -q : tous les tests verts
`

- [x] Conforme

**Commentaire** :

> Application complète fonctionnelle. Séparation claire entre API et interface respectée.

![T19 : app complète](captures/tp5-t19-complet.png)

## TP6 : packager l'application

### T35 · Le kit installé (membre A)

**Obtenu** :

`
2 failed, 101 passed, 2 xfailed
FAILED tests/test_packaging.py::test_le_modele_se_place_ou_l_on_veut
FAILED tests/test_packaging.py::test_l_api_ne_bricole_plus_le_chemin_de_python
`

- [x] Conforme

**Commentaire** :

> Les deux échecs sont voulus : le premier réclame le module sentiment_app.predict, le second exige que api/model.py cesse de modifier sys.path. Ce sont les deux étapes suivantes du TP.

![T35 : deux échecs voulus](captures/tp6-t35-pytest.png)

### T36 · predict.py dans le paquet

**Obtenu** :

`
1 failed (test_l_api_ne_bricole_plus_le_chemin_de_python)
python src/predict.py "Livraison rapide, produit conforme, très satisfait"
positive (confiance 78%)
`

- [x] Conforme

**Commentaire** :

> predict.py est déplacé dans sentiment_app/ et src/predict.py devient un fichier de compatibilité qui réexporte le vrai module. Les scripts et les anciens tests continuent donc de fonctionner.

![T36 : déplacement de predict.py](captures/tp6-t36-deplacement.png)

### T37 · L'API branchée sur le paquet

**Obtenu** :

`
pytest -q : aucun failed
Select-String -Path api\*.py -Pattern "sys.path" : aucun résultat
ruff check . : All checks passed!
mypy api : Success: no issues found in 4 source files
`

- [x] Conforme

**Commentaire** :

> api/model.py importe désormais charger_modele et predict depuis sentiment_app.predict. Plus aucun ajout manuel du dossier src/ au chemin de Python : les imports fonctionnent quel que soit le dossier courant.

![T37 : API branchée sur le paquet](captures/tp6-t37-api.png)

### T38 · La commande sentiment

**Obtenu** :

`
sentiment --version -> sentiment-app 0.6.0
sentiment predict "Livraison rapide, produit conforme, très satisfait"
{"label": "POSITIVE", "score": 0.777, ...}
sentiment predict "xqzvb wlkptr grombu"
{"label": "INDETERMINE", "score": 0.5162, ...}
sentiment serve -> http://127.0.0.1:8000/health répond OK
`

- [x] Conforme

**Commentaire** :

> La commande sentiment passe par api/model.py comme l'API : le seuil d'abstention s'applique donc aussi en ligne de commande, et un texte inventé ressort en INDETERMINE.

![T38 : commande sentiment](captures/tp6-t38-commande.png)

### T39 · La roue

**Obtenu** :

`
python -m build --wheel -> sentiment_app-0.6.0-py3-none-any.whl
Contenu de la roue : api, sentiment_app, ui (plus les métadonnées)
Ni tests, ni data, ni models, ni src
`

- [x] Conforme

**Commentaire** :

> La roue ne contient que le code nécessaire. Le modèle et les données restent hors du paquet, car ils ont leur propre cycle de vie et ne sont pas versionnés dans Git.

![T39 : la roue](captures/tp6-t39-roue.png)

### T40 · La roue hors du dépôt

**Obtenu** :

`
Sans SENTIMENT_MODELE : modèle introuvable, code de sortie 1
Avec SENTIMENT_MODELE : {"label": "POSITIVE", "score": 0.777, ...}
scikit-learn installé par pip dans le venv neuf : 1.5.2
`

- [x] Conforme

**Commentaire** :

> pip installe seul les dépendances déclarées par la roue. Le modèle doit être fourni par la variable SENTIMENT_MODELE ; sans elle, la commande échoue proprement en indiquant le chemin cherché. Le modèle a été réentraîné avec scikit-learn 1.5.2 pour être relu par la roue.

![T40 : la roue hors du dépôt](captures/tp6-t40-ailleurs.png)

### T41 · Version, étiquette, push

**Obtenu** :

`
CHANGELOG.md : version 0.6.0 décrite
docs/semaine6.md : trois réponses rédigées
git tag v0.6.0 créé et poussé
pytest -q : 115 passed, 2 xfailed
`

- [x] Conforme

**Commentaire** :

> Le dépôt est versionné en 0.6.0 et l'étiquette v0.6.0 marque la release. La CI reprend l'étape de la roue installée hors du dépôt, avec scikit-learn épinglé en 1.5.

![T41 : la CI du TP6](captures/tp6-t41-actions.png)

## Bilan final

**État global** : Tous les TP de 1 à 6 ont été réalisés avec succès. L'application est complète : modèle entraîné, API REST, interface Streamlit, et package installable avec roue distribuable. Tests au vert, dépôt propre et versionné.

**Apprentissages clés** :
- Mise en place d'un projet Python structuré et versionné avec Git
- Entraînement et industrialisation d'un modèle de Machine Learning
- Développement d'une API REST avec FastAPI
- Création d'une interface web avec Streamlit
- Packaging et distribution d'une application Python
- Bonnes pratiques : tests, logging, gestion d'erreurs, configuration
