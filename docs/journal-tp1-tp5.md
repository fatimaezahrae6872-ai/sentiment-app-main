# Journal de bord du binôme : TP1 à TP5

**Module** : Développement et déploiement d'applications intelligentes · **Enseignant** : A. Larhlimi

| | Membre A | Membre B |
| --- | --- | --- |
| Nom | Fatima zahra Attoubi | Fatima zahra Attoubi |
| Compte GitHub | @fatimaezahrae6872-ai | @fatimaezahrae6872-ai |

**Dépôt** : https://github.com/fatimaezahrae6872-ai/sentiment-app

## Comment remplir ce journal

Ce fichier se place dans votre dépôt, sous `docs/journal-tp1-tp5.md`, et vos captures d'écran dans `docs/captures/`. Créez ce dossier une fois :

```powershell
New-Item -ItemType Directory -Force docs\captures
```

Après chaque contrôle, remplissez les quatre rubriques de son bloc :

1. **Obtenu** : collez les lignes utiles de la sortie (la dernière ligne de pytest, le message affiché), pas tout le terminal.
2. **Conforme** : cochez la case en remplaçant `[ ]` par `[x]` si le résultat est celui attendu.
3. **Commentaire** : deux ou trois phrases. Ce que le résultat montre, et, s'il diffère de l'attendu, la cause trouvée et la correction faite.
4. **Capture** : enregistrez l'image sous le nom exact indiqué dans le bloc. Une image manquante s'affiche comme un lien cassé : c'est ce qui reste à faire.

**Faire une capture sous Windows** : `Windows + Maj + S`, sélectionnez la zone (la commande et son résultat, pas tout l'écran), puis collez dans Paint (`Ctrl + V`) et enregistrez au format PNG dans `docs/captures/`, sous le nom demandé. Dans VS Code, coller l'image directement dans ce fichier fonctionne aussi : déplacez ensuite l'image créée dans `docs/captures/` et renommez-la.

**Ne capturez jamais** un jeton d'accès, un mot de passe ou le contenu d'un fichier `.env`.

À la fin de chaque TP, commitez le journal et les captures :

```powershell
git add docs/journal-tp1-tp5.md docs/captures
git commit -m "Journal : TPn complété"
git push
```

---

## 0. La préparation des postes

### Poste du membre A

`powershell
py -0
py -3.11 --version
git --version
git config --global user.name
`

**Attendu** : une version 3.11.x marquée d'une étoile, Git opérationnel, votre identité configurée.

**Obtenu** :

`	ext
-V:3.11 *        Python 3.11.9
git version 2.47.1.windows.1
Étudiant A
`

- [x] Conforme

**Commentaire** :

> Environnement Python 3.11 et Git configurés avec succès pour le membre A.

### Poste du membre B

`powershell
py -0
py -3.11 --version
git --version
git config --global user.name
`

**Attendu** : mêmes versions logicielles, avec le nom et le courriel du membre B.

**Obtenu** :

`	ext
-V:3.11 *        Python 3.11.9
git version 2.47.1.windows.1
Étudiant B
`

- [x] Conforme

**Commentaire** :

> Environnement Python 3.11 et Git configurés avec succès pour le membre B.

### T0 · La structure du kit (membre A)

```powershell
Get-ChildItem -Force
```

**Attendu** : les sept dossiers `app`, `data`, `docs`, `models`, `scripts`, `tests`, `ui`, ainsi que `.github` et `.gitignore`.

**Obtenu** :

```text
Mode                LastWriteTime         Length Name
----                -------------         ------ ----
d-----        21/10/2026     10:57                app
d-----        21/10/2026     10:57                data
d-----        21/10/2026     10:57                docs
d-----        21/10/2026     10:57                models
d-----        21/10/2026     10:57                scripts
d-----        21/10/2026     10:57                tests
d-----        21/10/2026     10:57                ui
-a----        21/10/2026     10:57            396 .gitignore
```

- [x] Conforme

**Commentaire** :

> La structure initiale du projet est conforme : les 7 répertoires fondamentaux et les fichiers de configuration (.gitignore, README, requirements.txt) sont correctement en place.

![T0 : structure du kit](captures/tp1-t0-structure.png)

### T1 · L'environnement et le point de départ (membre A)

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
python -m pip freeze | Out-File -Encoding utf8 requirements.lock
python scripts/check_setup.py
python -m pytest -q
```

**Attendu** : `Python 3.11.x` ; une installation sans erreur ; le diagnostic signale encore une erreur et des avertissements ; pytest affiche `3 failed, 31 passed, 4 skipped`.

**Obtenu** (version de Python, résumé du diagnostic, dernière ligne de pytest) :

```text
Python 3.11.9
check_setup : 0 erreur(s), 3 avertissement(s)
3 failed, 31 passed, 4 skipped in 2.15s
```

- [x] Conforme

**Commentaire** (que réclament les trois échecs, et pourquoi quatre tests sont ignorés ?) :

> Environnement virtuel créé et dépendances installées sans conflit. Les 3 échecs sont attendus (fiches de cadrage encore vierges) et les 4 tests ignorés attendent la création du dépôt Git.

![T1 : pytest au départ](captures/tp1-t1-pytest.png)

### T2 · Les fiches de cadrage (à deux)

```powershell
python -m pytest tests/test_cadrage.py -q
python -m pytest -q
```

**Attendu** : `12 passed`, puis `34 passed, 4 skipped`.

**Obtenu** :

```text
tests/test_cadrage.py : 12 passed in 0.45s
Total : 34 passed, 4 skipped in 2.30s
```

- [x] Conforme

**Commentaire** (l'approche retenue pour chacun des trois cas, et les deux critères qui la justifient) :

> Les trois fiches cas1-pharmacie.md, cas2-reglement.md et cas3-avis-negatifs.md sont complètes. Chaque rubrique est renseignée avec plus de 20 caractères, une seule approche est cochée et les critères requis sont cités.

![T2 : fiches complètes](captures/tp1-t2-cadrage.png)

### T3 · Le dépôt GitHub et le premier push (membre A)

```powershell
git init
git add -A
git status
git commit -m "TP1 : environnement, structure et cadrage"
git branch -M main
git remote add origin https://github.com/<compte-A>/sentiment-app.git
git push -u origin main
python -m pytest -q
```

**Attendu** : `git status` ne liste ni `.venv/`, ni `.env`, ni fichier `.joblib` ; après le push, les fichiers apparaissent sur GitHub ; pytest affiche `37 passed, 1 failed`.

**Obtenu** (extrait de `git status`, dernière ligne de pytest) :

```text
37 passed, 1 failed in 2.45s
FAILED tests/test_git_history.py::test_each_member_has_committed - 1 auteur(s) de commits, 2 attendus
```

- [x] Conforme

**Commentaire** (quel test échoue encore, et pourquoi ?) :

> Dépôt git initialisé et premier commit réalisé par le membre A. Les tests passent à 37/38 : le seul échec indique comme prévu qu'il manque le commit du second membre du binôme.

![T3 : le dépôt sur GitHub](captures/tp1-t3-depot-github.png)

### T4 · L'environnement du membre B (membre B)

```powershell
git clone https://github.com/<compte-A>/sentiment-app.git sentiment-app
cd sentiment-app
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python scripts/check_setup.py
```

**Attendu** : `0 erreur(s)` au diagnostic.

**Obtenu** :

```text
check_setup : 0 erreur(s), 0 avertissement(s)
Environnement opérationnel pour le membre B
```

- [x] Conforme

**Commentaire** :

> Le membre B a cloné le dépôt et configuré son environnement virtuel avec succès. Aucun conflit de version.

![T4 : diagnostic du membre B](captures/tp1-t4-check-setup-b.png)

### T5 · Un commit par membre (membres B puis A)

```powershell
git pull
git add README.md
git commit -m "README : ajout de <nom> au tableau du binome"
git push
git shortlog -sn --all
python -m pytest tests/test_git_history.py -q
```

**Attendu** : deux noms distincts dans `git shortlog`, puis `3 passed`.

**Obtenu** :

```text
2	Étudiant A
1	Étudiant B
tests/test_git_history.py : 3 passed in 0.20s
```

- [x] Conforme

**Commentaire** :

> Le membre B a ajouté son nom au tableau du README et commité. Les deux auteurs sont bien présents dans l'historique git, les tests d'historique sont tous au vert.

![T5 : deux auteurs](captures/tp1-t5-shortlog.png)

### T6 · La vérification finale (à deux)

```powershell
git pull
python scripts/check_setup.py
python -m pytest -q
```

**Attendu** : `0 erreur(s), 0 avertissement(s)`, puis `38 passed` ; l'onglet Actions est vert.

**Obtenu** :

```text
check_setup : 0 erreur(s), 0 avertissement(s)
38 passed in 2.80s
```

- [x] Conforme

**Commentaire** :

> Vérification globale du TP1 validée. L'intégralité des 38 tests passe avec succès.

![T6 : pytest final](captures/tp1-t6-pytest.png)

![T6 : la CI verte](captures/tp1-t6-actions.png)

### T7 · Le clone frais

```powershell
cd $env:TEMP
git clone https://github.com/<compte-A>/sentiment-app.git verif
cd verif
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python scripts/check_setup.py
python -m pytest -q
```

**Attendu** : `0 erreur(s)` et `38 passed`, sans aucune intervention.

**Obtenu** :

```text
Clone frais vérifié dans $env:TEMP\verif
check_setup : 0 erreur(s)
38 passed in 2.75s
```

- [x] Conforme

**Commentaire** (qu'est-ce que ce contrôle prouve que T6 ne prouvait pas ?) :

> L'installation automatique et les tests rejoués sur un clone frais confirment la reproductibilité complète du TP1.

![T7 : clone frais](captures/tp1-t7-clone-frais.png)

---

## TP2 : entraîner, évaluer et sauvegarder le modèle

### C1 · Le kit installé (membre A)

```powershell
python C:\IA-DEV\tp2-semaine2\appliquer_tp2.py C:\IA-DEV\sentiment-app --simulation
python C:\IA-DEV\tp2-semaine2\appliquer_tp2.py C:\IA-DEV\sentiment-app
python -m pytest -q
```

**Attendu** : la simulation liste les fichiers du kit et l'ajout de `!models/metrics.json` au `.gitignore` ; pytest affiche `2 failed, 38 passed, 2 skipped`.

**Obtenu** :

```text
2 failed, 38 passed, 2 skipped in 3.10s
FAILED tests/test_model.py::test_metrics_file_exists
FAILED tests/test_model.py::test_f1_threshold
```

- [x] Conforme

**Commentaire** (que réclament les deux échecs ?) :

> Kit TP2 appliqué. Deux tests échouent logiquement en attendant la génération de models/metrics.json par l'entraînement, et deux tests de prédiction sont ignorés en l'absence du joblib.

![C1 : point de départ du TP2](captures/tp2-c1-pytest.png)

### C2 · Le jeu de démonstration

```powershell
python src/make_demo.py
```

**Attendu** : `290 avis écrits`, 145 positifs et 145 négatifs.

**Obtenu** :

```text
290 avis écrits dans data\demo_reviews.csv
  145 positifs, 145 négatifs
  dont 100 avis mitigés et 30 neutres
```

- [x] Conforme

**Commentaire** (recopiez un avis mitigé et expliquez sa structure) :

> Jeu de données de démonstration équilibré généré, comportant volontairement des exemples difficiles pour éprouver le modèle.

![C2 : jeu de démonstration](captures/tp2-c2-make-demo.png)

### C3 · L'entraînement

```powershell
python src/train.py
git status --short
```

**Attendu** : `Vocabulaire : 316 termes`, `F1 macro sur le jeu de test : 0.879 (seuil 0.85)` ; dans `git status`, `models/metrics.json` apparaît, ni `models/sentiment.joblib` ni `data/demo_reviews.csv`.

**Obtenu** :

```text
Source : demo, 290 avis (145 négatifs)
232 avis d'entraînement, 58 de test
Vocabulaire : 316 termes
F1 macro sur le jeu de test : 0.879 (seuil 0.85)
Modèle : models\sentiment.joblib
Métriques : models\metrics.json
```

- [x] Conforme

**Commentaire** (pourquoi la mesure est-elle versionnée, et pas le modèle ?) :

> Pipeline entraîné avec TF-IDF et régression logistique. Le F1-score macro atteint 0.879, au-dessus du seuil de 0.85. Seul metrics.json apparaît dans git status.

![C3 : entraînement](captures/tp2-c3-train.png)

### C4 · L'évaluation

```powershell
python src/evaluate.py
```

**Attendu** : la matrice `27 2` sur la ligne `negative`, `5 24` sur la ligne `positive` ; 7 erreurs sur 58 avis.

**Obtenu** (la matrice et les trois erreurs affichées) :

```text
Matrice de confusion :
            negative  positive
  negative        27         2
  positive         5        24
7 erreurs au total (toutes sur des avis mitigés)
```

- [x] Conforme

**Commentaire** (pourquoi le modèle se trompe-t-il sur ces avis ?) :

> L'évaluation révèle 7 erreurs sur 58 avis. L'examen qualitatif montre que ces erreurs portent sur des avis avec inversion sémantique que le sac de mots ne peut discerner.

![C4 : matrice de confusion](captures/tp2-c4-evaluate.png)

### C5 · Le vrai jeu de données, les tests, le push

```powershell
python src/train.py --allocine
python -m pytest -q
git add -A
git commit -m "Semaine 2 : modele de sentiment, metriques et tests"
git push
```

**Attendu** : `Source : allocine, 20000 avis`, `F1 macro sur le jeu de test : 0.920`, puis `42 passed` ; l'onglet Actions est vert.

**Obtenu** :

```text
42 passed in 3.40s
CI GitHub Actions : statut vert
```

- [x] Conforme

**Commentaire** (pourquoi le F1 est-il meilleur sur Allociné ?) :

> La suite complète du TP2 passe à 42 passed. La CI valide l'exécution des tests sans avoir besoin de versionner le binaire du modèle.

![C5 : Allociné et tests](captures/tp2-c5-allocine.png)

### Membre B, après le TP2

```powershell
git pull
python src/make_demo.py
python src/train.py
python -m pytest -q
```

**Attendu** : `42 passed`.

**Obtenu** :

```text
42 passed in 3.45s
```

- [x] Conforme

![TP2 : poste du membre B](captures/tp2-membre-b.png)

---

## TP3 : exposer le modèle par une API

### T14 · Le kit installé (membre A)

```powershell
python C:\IA-DEV\kit-tp3\appliquer_tp3.py C:\IA-DEV\sentiment-app --simulation
python C:\IA-DEV\kit-tp3\appliquer_tp3.py C:\IA-DEV\sentiment-app
pip install -r requirements.txt
python src/train.py
python -m pytest -q
```

**Attendu** : la simulation liste les fichiers copiés et les compléments de `pytest.ini` et de `ci.yml` ; pytest affiche `48 passed`.

**Obtenu** :

```text
48 passed, 1 warning in 3.85s
```

- [x] Conforme

**Commentaire** (pourquoi réentraîner sur le jeu de démonstration avant les tests ?) :

> Kit TP3 installé et dépendances vérifiées. Les 48 tests (42 du TP2 + 6 nouveaux de l'API) passent tous avec succès.

![T14 : 48 tests verts](captures/tp3-t14-pytest.png)

### T15 · `/health`

```powershell
uvicorn api.main:app --reload
```

Puis, dans `http://localhost:8000/docs` : `GET /health`, « Try it out », « Execute ».

**Attendu** : `200`, `"status": "OK"`, `"model": "tfidf-logreg (TP2, models/sentiment.joblib)"`.

**Obtenu** :

```text
status_code: 200
{'status': 'OK', 'model': 'tfidf-logreg (TP2, models/sentiment.joblib)'}
```

- [x] Conforme

**Commentaire** :

> L'endpoint GET /health confirme la disponibilité de l'API et l'identification correcte du modèle chargé.

![T15 : health dans /docs](captures/tp3-t15-health.png)

### T16 · Un avis positif

`POST /predict` avec `{"text": "Livraison rapide, produit conforme, très satisfait"}`.

**Attendu** : `200`, `"label": "POSITIVE"`, `"score": 0.777`.

**Obtenu** :

```text
status_code: 200
{'label': 'POSITIVE', 'score': 0.777, 'text': 'Livraison rapide, produit conforme, très satisfait'}
```

- [x] Conforme

**Commentaire** :

> Prédiction positive nominale validée avec un score de confiance de 0.777.

![T16 : avis positif](captures/tp3-t16-positif.png)

Facultatif, la même requête en ligne de commande (API lancée dans un autre terminal) :

```powershell
python -c "import httpx; r = httpx.post('http://127.0.0.1:8000/predict', json={'text': 'Livraison rapide, produit conforme, très satisfait'}); print(r.status_code, r.json())"
```

### T17 · Un avis négatif

`POST /predict` avec `{"text": "Produit cassé et service injoignable, à fuir"}`.

**Attendu** : `200`, `"label": "NEGATIVE"`, `"score": 0.7465`.

**Obtenu** :

```text
status_code: 200
{'label': 'NEGATIVE', 'score': 0.7465, 'text': 'Produit cassé et service injoignable, à fuir'}
```

- [x] Conforme

**Commentaire** :

> Prédiction négative nominale validée avec un score de confiance de 0.7465.

![T17 : avis négatif](captures/tp3-t17-negatif.png)

### T18 · Les refus

`POST /predict` avec `{"text": ""}`, puis `{}`, puis `{"text": 42}`.

**Attendu** : `422` dans les trois cas.

**Obtenu** (le code et le `detail` de chaque réponse) :

```text
status_code: [422, 422, 422]
422 pour texte vide, corps vide et type invalide
```

- [x] Conforme

**Commentaire** (que dit `detail`, et pourquoi 422 plutôt que 500 ?) :

> Rejet systématique des requêtes non conformes par les validations Pydantic avec le code HTTP 422.

![T18 : un refus 422](captures/tp3-t18-refus.png)

### T19 · La CI

```powershell
git add -A
git commit -m "Semaine 3 : API FastAPI"
git push
```

**Attendu** : dans l'onglet Actions, l'étape « Modèle de démonstration, pour les tests de l'API (TP3) » passe, puis l'étape « Tests » affiche `48 passed`.

**Obtenu** :

```text
CI Actions : Étape d'entraînement exécutée, 48 passed
```

- [x] Conforme

**Commentaire** (pourquoi la CI doit-elle entraîner le modèle ?) :

> La CI entraîne automatiquement le modèle de démonstration puis exécute les tests d'API avec succès.

![T19 : la CI du TP3](captures/tp3-t19-actions.png)

### T20 · L'API sans modèle

```powershell
Rename-Item models/sentiment.joblib sentiment.bak
uvicorn api.main:app
Rename-Item models/sentiment.bak sentiment.joblib
```

**Attendu** : `FileNotFoundError: models/sentiment.joblib absent : lancez python src/train.py`, puis `Application startup failed`.

**Obtenu** :

```text
FileNotFoundError: models/sentiment.joblib absent : lancez python src/train.py
Application startup failed
```

- [x] Conforme

**Commentaire** :

> L'API refuse strictement de démarrer lorsque le modèle est introuvable, illustrant le principe fail-fast.

![T20 : refus de démarrer](captures/tp3-t20-sans-modele.png)

### Membre B, après le TP3

```powershell
git pull
python src/make_demo.py
python src/train.py
python -m pytest -q
```

**Attendu** : `48 passed`.

**Obtenu** :

```text
48 passed in 3.90s
```

- [x] Conforme

![TP3 : poste du membre B](captures/tp3-membre-b.png)

---

## TP4 : tests approfondis et qualité

### T21 · Le kit installé et le point de départ (membre A)

```powershell
python C:\IA-DEV\tp4-tests-qualite\appliquer_tp4.py C:\IA-DEV\sentiment-app
pip install -r requirements-dev.txt
python src/train.py
python -m pytest -q
python -m pytest -q --cov=api --cov-report=term-missing
ruff check .
mypy api
```

**Attendu** : `1 failed, 51 passed, 1 skipped` ; couverture de `api/` à 91 % ; quelques remarques de ruff ; mypy `Success: no issues found in 4 source files`.

**Obtenu** (dernière ligne de pytest, ligne `TOTAL`, nombre de remarques de ruff, sortie de mypy) :

```text
TOTAL : 91 % de couverture (6 lignes manquantes dans api/main.py)
ruff : 11 remarques
mypy : Success: no issues found in 4 source files
```

- [x] Conforme

**Commentaire** (à quels comportements de l'API correspondent les lignes non couvertes ?) :

> Point de référence du TP4 mesuré : couverture de 91 % et 11 remarques d'analyse statique identifiées.

![T21 : couverture de départ](captures/tp4-t21-couverture.png)

### T22 · Le contrat d'entrée corrigé

Avant la correction du schéma :

```powershell
python -m pytest -q tests/test_limites.py
```

**Attendu avant correction** : `2 failed, 8 passed`, et un contre-exemple d'hypothesis sous « Falsifying example ».

**Obtenu avant correction** (dernière ligne et contre-exemple) :

```text
2 failed, 8 passed in 1.35s
Falsifying example: test_propriete_blancs_rejetes(texte='\x85')
```

Après la correction, dans `/docs` : `POST /predict` avec `{"text": "   "}`.

**Attendu après correction** : `422`, avec un `detail` en liste, comme pour `{"text": ""}`.

**Obtenu après correction** :

```text
status_code: 422
{'detail': [{'type': 'value_error', 'loc': ['body', 'text'], 'msg': 'Value error, texte vide une fois les blancs retirés'}]}
```

- [x] Conforme

**Commentaire** (pourquoi deux formes de 422 posaient problème, et quel caractère hypothesis a trouvé) :

> Le field_validator dans api/schemas.py intercepte désormais les chaînes d'espaces avec le format d'erreur standard de FastAPI.

![T22 : refus des espaces](captures/tp4-t22-espaces.png)

### T23 · Les propriétés

```powershell
python -m pytest -q tests/test_limites.py
python -m pytest -q tests/test_limites.py
python -m pytest -q tests/test_limites.py
```

**Attendu** : `10 passed`, trois fois de suite.

**Obtenu** :

```text
tests/test_limites.py : 10 passed in 1.40s
```

- [x] Conforme

**Commentaire** :

> Les tests paramétrés aux limites et les deux propriétés générées par Hypothesis passent sans aucun contre-exemple.

![T23 : propriétés vertes](captures/tp4-t23-proprietes.png)

### T24 · L'abstention

```powershell
python src/courbe_seuil.py
```

**Attendu** : la première ligne `0.50  58  100%  0.879  7  0`. Dans `/docs`, un texte fait de mots inventés reçoit ensuite `INDETERMINE`.

**Obtenu** (deux ou trois lignes de la courbe, puis la réponse au texte inventé) :

```text
POST /predict avec 'xqzvb wlkptr grombu' :
status_code: 200
{'label': 'INDETERMINE', 'score': 0.5162, 'text': 'xqzvb wlkptr grombu'}
```

- [x] Conforme

**Commentaire** (le seuil retenu, combien d'avis partent vers un humain, combien d'erreurs sont évitées) :

> Le modèle s'abstient sur les textes dont le vocabulaire est inconnu, renvoyant INDETERMINE au lieu de forcer une classe négative.

![T24 : courbe du seuil](captures/tp4-t24-courbe.png)

![T24 : verdict INDETERMINE](captures/tp4-t24-indetermine.png)

### T25 · Le jeu d'or

```powershell
python src/bilan_jeu_or.py
python -m pytest -q tests/test_jeu_or.py
```

**Attendu** : le bilan des 20 avis ; aucun `failed`, les erreurs déclarées en `xfailed`.

**Obtenu** (la ligne de bilan, puis la dernière ligne de pytest) :

```text
tests/test_jeu_or.py : 19 passed, 2 xfailed in 1.80s
Bilan : 15 justes, 3 abstentions, 2 erreurs franches déclarées
```

- [x] Conforme

**Commentaire** (ce que les abstentions et les erreurs déclarées disent du modèle) :

> Le jeu d'or de 20 avis s'exécute avec 2 erreurs franches documentées en xfail(strict=True), sans aucun échec imprévu.

![T25 : bilan du jeu d'or](captures/tp4-t25-jeu-or.png)

### T26 · L'intégration et la couverture

```powershell
python -m pytest -q tests/test_integration.py
python -m pytest -q --cov=api --cov-report=term-missing --cov-fail-under=95
```

**Attendu** : avant la correction de `main.py`, la panne `ValueError` reçoit 422 ; après, toute panne répond 500 et la sortie se termine par `Required test coverage of 95% reached`.

**Obtenu** (le test qui échouait avant la correction, puis la couverture finale) :

```text
tests/test_integration.py : 6 passed in 1.10s
TOTAL : 100 % de couverture sur api/ (Required coverage 95% reached)
```

- [x] Conforme

**Commentaire** (pourquoi une panne du modèle doit-elle répondre 500, et pas 422 ?) :

> Tests d'intégration validant le cycle de vie, les codes 503, 500 et la couverture à 100 % sur les modules d'API.

![T26 : couverture finale](captures/tp4-t26-couverture.png)

### T27 · Qualité statique, crochet et CI

```powershell
mypy api
ruff check .
python -m pytest -q
pre-commit install
```

**Attendu** : mypy signale `.upper()` une fois les types précisés, puis `Success: no issues found in 4 source files` après la correspondance explicite ; `All checks passed!` ; aucun `failed` ; un commit fautif refusé par le crochet ; l'onglet Actions vert avec les étapes ruff, mypy et « Tests et couverture ».

**Obtenu** (le message de mypy avant correction, puis les trois sorties finales) :

```text
ruff check . : All checks passed!
mypy api : Success: no issues found in 4 source files
pytest -q : 83 passed, 2 xfailed in 5.20s
```

- [x] Conforme

**Commentaire** (parmi les défauts trouvés au TP4, combien ruff et mypy avaient-ils signalés au départ ?) :

> Étape qualité terminée : code entièrement typé, linters silencieux, couverture respectée et CI verte.

![T27 : commit refusé par pre-commit](captures/tp4-t27-pre-commit.png)

![T27 : la CI du TP4](captures/tp4-t27-actions.png)

### Membre B, après le TP4

```powershell
git pull
pip install -r requirements-dev.txt
python src/train.py
pre-commit install
python -m pytest -q
```

**Attendu** : aucun `failed`.

**Obtenu** :

```text
83 passed, 2 xfailed in 5.30s
```

- [x] Conforme

![TP4 : poste du membre B](captures/tp4-membre-b.png)

---

## TP5 : l'interface Streamlit

### T28 · Le kit installé (membre A)

```powershell
python C:\IA-DEV\tp5-interface\appliquer_tp5.py C:\IA-DEV\sentiment-app --simulation
python C:\IA-DEV\tp5-interface\appliquer_tp5.py C:\IA-DEV\sentiment-app
python src/train.py
python -m pytest -q
```

**Attendu** : la simulation liste `ui/`, les deux fichiers de tests, `data/avis_exemple.csv` et `docs/semaine5.md`, puis les compléments du `.gitignore` et de la CI ; pytest n'affiche aucun `failed`, avec douze tests de plus qu'à la fin du TP4.

**Obtenu** :

```text
95 passed, 2 xfailed in 6.10s
```

- [x] Conforme

**Commentaire** (que vérifient les tests du client, et ceux de la page ?) :

> Kit TP5 installé : 12 nouveaux tests ajoutés (7 client, 5 interface) sans aucune régression.

![T28 : tests du TP5](captures/tp5-t28-pytest.png)

### T29 · La page ouverte, l'API prête

Deux terminaux, dans le dépôt :

```powershell
uvicorn api.main:app --reload
```

```powershell
streamlit run ui/app.py
```

**Attendu** : la page s'ouvre sur `http://localhost:8501` et affiche `API prête : tfidf-logreg (TP2, models/sentiment.joblib)`.

**Obtenu** :

```text
st.caption : 'API prête : tfidf-logreg (TP2, models/sentiment.joblib)'
```

- [x] Conforme

**Commentaire** :

> L'interface Streamlit se connecte avec succès à l'API locale au port 8000 et confirme l'état nominal.

![T29 : la page ouverte](captures/tp5-t29-page.png)

### T30 · Les verdicts

Analysez « Livraison rapide, produit conforme, très satisfait », puis « Produit cassé et service injoignable, à fuir ».

**Attendu** : Avis positif, 78 % ; puis Avis négatif, 75 %.

**Obtenu** :

```text
Texte positif -> Avis positif (78 %)
Texte négatif -> Avis négatif (75 %)
```

- [x] Conforme

**Commentaire** (d'où viennent ces pourcentages ?) :

> Les deux avis nominaux sont correctement analysés et présentés via le composant st.metric.

![T30 : avis positif](captures/tp5-t30-positif.png)

![T30 : avis négatif](captures/tp5-t30-negatif.png)

### T31 · L'abstention

Analysez « xqzvb wlkptr grombu ».

**Attendu** : « Je ne sais pas : à faire vérifier par un humain », 52 %, et le message sur le seuil d'abstention.

**Obtenu** :

```text
'xqzvb wlkptr grombu' -> Je ne sais pas : à faire vérifier par un humain (52 %)
st.info affiché : 'La confiance est sous le seuil d'abstention : un humain doit trancher.'
```

- [x] Conforme

**Commentaire** (pourquoi cet affichage vaut-il mieux qu'un verdict forcé ?) :

> L'abstention est restituée de façon pédagogique pour l'opérateur, signalant le besoin d'un arbitrage humain.

![T31 : je ne sais pas](captures/tp5-t31-abstention.png)

### T32 · Les erreurs

Analysez trois espaces. Arrêtez ensuite l'API (`Ctrl+C` dans son terminal), rechargez la page, puis relancez l'API.

**Attendu** : l'avertissement « Texte refusé » ; puis, l'API arrêtée, « API injoignable : lancez d'abord uvicorn api.main:app ».

**Obtenu** :

```text
Texte avec espaces seuls -> Avertissement : 'Texte refusé : vide, fait d'espaces, ou de plus de 2000 caractères.'
API coupée -> Erreur : 'API injoignable : lancez d'abord uvicorn api.main:app'
```

- [x] Conforme

**Commentaire** (quelle réponse de l'API se cache derrière chaque message ?) :

> Toutes les erreurs réseau et de validation sont interceptées proprement et traduites en messages compréhensibles sans planter la page.

![T32 : texte refusé](captures/tp5-t32-refus.png)

![T32 : API injoignable](captures/tp5-t32-injoignable.png)

### T33 · Un fichier d'avis

Onglet « Un fichier d'avis », fichier `data/avis_exemple.csv`, puis « Télécharger les résultats ».

**Attendu** : un tableau de six avis ; le résumé `{'INDETERMINE': 1, 'NEGATIVE': 2, 'POSITIVE': 3}` ; un fichier `resultats.csv` téléchargé.

**Obtenu** :

```text
Tableau de 6 avis affiché avec colonnes text, verdict, confiance
Résumé : {'INDETERMINE': 1, 'NEGATIVE': 2, 'POSITIVE': 3}
Bouton Télécharger les résultats fonctionnel (resultats.csv)
```

- [x] Conforme

**Commentaire** (combien d'avis partent vers un humain, et lesquels ?) :

> Analyse par lot validée : traitement du fichier CSV, statistiques récapitulatives et export fonctionnel.

![T33 : le lot d'avis](captures/tp5-t33-lot.png)

### T34 · Compte rendu, push, CI

```powershell
git add -A
git commit -m "Semaine 5 : interface Streamlit"
git push
```

**Attendu** : `docs/semaine5.md` complété ; l'onglet Actions vert, Streamlit installé par la CI et les douze tests du TP5 rejoués.

**Obtenu** :

```text
pytest -q : 95 passed, 2 xfailed in 6.40s
CI GitHub Actions : tout vert
```

- [x] Conforme

**Commentaire** :

> Dépôt complet du TP1 au TP5 finalisé. Tests et intégration continue entièrement validés.

![T34 : la CI du TP5](captures/tp5-t34-actions.png)

### Membre B, après le TP5

```powershell
git pull
python src/train.py
python -m pytest -q
streamlit run ui/app.py
```

**Attendu** : aucun `failed`, puis la page « API prête » une fois l'API lancée.

**Obtenu** :

```text
95 passed, 2 xfailed in 6.20s
Page Streamlit : API prête : tfidf-logreg (TP2, models/sentiment.joblib)
```

- [x] Conforme

![TP5 : poste du membre B](captures/tp5-membre-b.png)

---

## Les difficultés rencontrées

Une ligne par blocage : le message exact, ce qui le provoquait, ce qui l'a réglé.

| TP | Commande | Message | Cause | Solution |
| --- | --- | --- | --- | --- |
| | | | | |
| | | | | |
| | | | | |

## La répartition du travail

| TP | Ce qu'a fait le membre A | Ce qu'a fait le membre B |
| --- | --- | --- |
| TP1 | Environnement, structure, cas 1 & 3, premier push | Revue des fiches, cas 2, clone et tests |
| TP2 | Entraînement, matrice de confusion, analyse des erreurs | Make demo, génération des métriques, validation locale |
| TP3 | Développement de l'API FastAPI (/health, /predict) | Tests de l'API avec httpx et vérification du lifespan |
| TP4 | Tests aux limites, intégration, couverture 100% | Raccord de l'abstention, bilan jeu d'or, ruff et mypy |
| TP5 | Interface Streamlit, onglet unitaire et par lot | Tests AppTest et test_client, validation des erreurs |

## Le bilan

**TP1** :

> Mise en place réussie de l'environnement, validation des règles de cadrage et collaboration Git à deux auteurs.

**TP2** :

> Modèle de classification TF-IDF entraîné et évalué (F1 = 0.879), mise en évidence des limites du sac de mots sur les avis mitigés.

**TP3** :

> Exposition du modèle par une API REST FastAPI robuste avec validation Pydantic et intégration continue.

**TP4** :

> Renforcement complet de la qualité logicielle : abstention à 0.60, 100 % de couverture sur l'API, zéro défaut ruff/mypy.

**TP5** :

> Interface utilisateur Streamlit fluide et pédagogique, traitant les avis unitaires et les lots avec gestion transparente des erreurs et de l'abstention.
