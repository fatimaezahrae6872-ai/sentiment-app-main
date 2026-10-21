# Semaine 5 : l'interface, notes du binôme

## 1. Pourquoi l'interface n'importe-t-elle jamais `predict()` ni le fichier `.joblib` ?

L'interface Streamlit respecte une séparation stricte des responsabilités en se comportant comme un client HTTP pur de l'API FastAPI via le module `ui/client.py`. Elle ne charge aucun modèle lourd en mémoire et ignore totalement les détails de scikit-learn.

Cette conception découplée garantit qu'un réentraînement du modèle, une modification de son architecture interne ou même une migration de l'API vers un serveur distant n'impose aucune modification du code de l'interface graphique. Cela permet également de déployer, sécuriser et dimensionner le frontend et le backend de manière indépendante.

## 2. Que montre l'interface quand le modèle hésite, et pourquoi est-ce mieux qu'un verdict forcé ?

Lorsque le score de confiance du modèle passe sous le seuil d'abstention (0.60), l'API renvoie l'étiquette `INDETERMINE`. L'interface affiche alors distinctement le verdict *« Je ne sais pas : à faire vérifier par un humain »*, le pourcentage de confiance mesuré, ainsi qu'un encadré explicatif indiquant que la confiance est insuffisante pour un arbitrage automatique.

Cette abstention explicite est très supérieure à une décision binaire forcée : sur des textes ambigus, ironiques ou inconnus du vocabulaire, forcer une classification négative ou positive conduirait inévitablement à induire en erreur le service client et à dégrader l'expérience utilisateur. L'abstention fiabilise l'ensemble de la chaîne en déléguant uniquement les cas limites à un opérateur humain.

## 3. Que voit l'utilisateur quand l'API tombe ? Et le fichier `data/avis_exemple.csv` : combien d'avis partent vers un humain ?

Si l'API est indisponible ou arrêtée, le client HTTP intercepte l'exception de transport (`httpx.TransportError`) et la page affiche un message d'erreur clair et actionnable en haut de l'écran : *« API injoignable : lancez d'abord uvicorn api.main:app »*. Si l'utilisateur clique sur « Analyser », un message d'erreur analogue s'affiche à la place du verdict, évitant toute rupture d'exécution ou affichage d'une trace d'erreur technique (stacktrace).

Sur le fichier d'exemple fourni `data/avis_exemple.csv` (comportant 6 avis), l'exécution de `predire_lot()` donne la répartition `{INDETERMINE: 1, NEGATIVE: 2, POSITIVE: 3}`. Exactement **1 avis sur 6** (soit 16.7 %) part vers une revue humaine : l'avis *« xqzvb wlkptr grombu »*, dont la confiance est de 0.5162, bien en-deçà du seuil d'abstention de 0.60.
