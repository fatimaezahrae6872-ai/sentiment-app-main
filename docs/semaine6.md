# Semaine 6 : le paquet, notes du binôme

## 1. Pourquoi le modèle n'est-il pas dans la roue ? Comment le paquet le trouve-t-il ?

Le modèle n'est pas dans la roue parce qu'il change à un autre rythme que le code : on peut le
réentraîner sans republicer le paquet, et il n'est pas versionné dans Git. La roue ne contient donc
que le code. Le paquet cherche le modèle dans la variable d'environnement `SENTIMENT_MODELE` ; sans
elle, en développement, il utilise `models/sentiment.joblib` à la racine du dépôt. Hors du dépôt,
sans la variable, la commande répond « modèle introuvable » avec le chemin cherché, ce qui est le
comportement voulu.

## 2. Qu'est-ce qui a changé dans api/model.py quand predict() est entré dans le paquet, et pourquoi est-ce mieux ?

Les lignes qui ajoutaient `src/` à `sys.path`, avec leurs `# noqa: E402`, ont été remplacées par deux
imports explicites depuis `sentiment_app.predict`. L'import fonctionne partout où le paquet est
installé, sans dépendre du dossier courant ; ruff, mypy et l'éditeur suivent les imports ; et le test
`test_l_api_ne_bricole_plus_le_chemin_de_python` empêche le retour du bricolage.

## 3. La roue installée hors du dépôt : qu'a-t-il fallu lui fournir, et pourquoi scikit-learn est-il épinglé dans pyproject.toml ?

Il a fallu lui fournir le modèle, par `SENTIMENT_MODELE`. Les dépendances, pip les a installées seul,
d'après les métadonnées de la roue. scikit-learn est épinglé en 1.5 parce qu'un modèle sauvegardé ne
se relit qu'avec la version qui l'a produit : un modèle entraîné avec une autre version provoque
`AttributeError: 'LogisticRegression' object has no attribute 'multi_class'`. Pour la même raison,
la CI entraîne désormais avec scikit-learn 1.5.
