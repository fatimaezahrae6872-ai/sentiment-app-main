# Semaine 2 : modèle de sentiment, métriques et analyse des erreurs

## 1. Observations et métriques

L'entraînement du modèle sur le jeu de démonstration (`data/demo_reviews.csv`, 290 avis) produit un vocabulaire de 316 termes et atteint un F1-score macro de 0.879 sur le jeu de test (58 avis), dépassant le seuil d'exigence fixé à 0.85.

## 2. Analyse des erreurs du modèle

Sur les 58 avis du jeu de test évalués dans la matrice de confusion (27 vrais négatifs, 24 vrais positifs, 2 faux positifs, 5 faux négatifs), les 7 erreurs observées portent toutes sur des avis mitigés comportant un retournement de situation (par exemple : *« Taille trop petite et retour payant au déballage, sauf que ensuite produit conforme à la description »* classé négatif alors qu'il est positif, ou *« Service impeccable et livraison en avance sur le papier, sauf que ensuite produit cassé à l'arrivée »* classé positif alors qu'il est négatif).

Ces erreurs s'expliquent directement par la nature de l'approche par sac de mots (TF-IDF avec n-grammes courts) associée à une régression logistique : le modèle comptabilise les fréquences des termes positifs et négatifs sans appréhender l'ordre syntaxique global, la portée temporelle des conjonctions adversatives ni l'inversion de sens introduite par des tournures complexes.

Pour corriger ces confusions sans dégrader la robustesse du système, il conviendra d'adopter des représentations vectorielles denses (embeddings contextuels de type BERT ou sentence-transformers) capables de modéliser les dépendances à longue distance et l'orientation sémantique effective de la phrase.
