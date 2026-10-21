# Semaine 4 : tests approfondis et qualité, notes du binôme

## 1. Couverture

- Avant (étape A) : 91 % de couverture globale sur `api/`, avec 6 lignes non couvertes dans `api/main.py` (lignes 49, 77-79, 85-87).
- Pour chacune, le comportement qu'aucun test ne vérifiait :
  - Ligne 49 (`_classifier`) : le cas où le modèle est absent de `app.state`, devant répondre HTTP 503.
  - Lignes 77 à 79 (`except Exception`) : le déclenchement d'une erreur interne du modèle lors de la prédiction, devant répondre HTTP 500.
  - Lignes 85 à 87 : le bloc `if __name__ == "__main__"` exécuté lors d'un lancement manuel via uvicorn.
- Après (étape D) : 100 % de couverture sur les modules `api/main.py`, `api/model.py` et `api/schemas.py`. Les lignes 85 à 87 ont été annotées avec `# pragma: no cover` car ce bloc sert uniquement au lancement manuel hors du cycle de tests.

## 2. Défauts trouvés

| Symptôme | Test qui l'a révélé | Correction |
| --- | --- | --- |
| Espaces seuls renvoyant un 422 avec une chaîne `detail: "texte vide"` au lieu du format liste standard FastAPI | `tests/test_limites.py` et test hypothesis des blancs | Ajout d'un `field_validator` sur `PredictRequest.text` dans `api/schemas.py` appliquant `str.strip()` |
| Caractères d'espacement Unicode (ex. `\x85`) non détectés par les tests naïfs | `tests/test_limites.py::test_propriete_blancs_rejetes` (Hypothesis) | Rejet systématique dès le schéma d'entrée si le texte nettoyé est vide |
| Panne interne `ValueError` renvoyant 422 avec fuite du message d'erreur interne au client | `tests/test_integration.py::test_panne_modele_500` | Suppression du bloc `except ValueError` dans `api/main.py` pour unifier les erreurs serveur sous HTTP 500 avec message opaque (`from None`) |
| Texte sans mot connu classé négatif avec une confiance factice (0.5162) | Essai avec textes inventés et `tests/test_jeu_or.py` | Implémentation du seuil d'abstention à 0.60 renvoyant `INDETERMINE` dans `api/model.py` |
| Types de retour trop permissifs permettant des incohérences d'étiquettes non détectées | Exécution de mypy avec typage explicite | Définition des types `TypedDict` (`Resultat`, `Prediction`) et du type littéral `Label = Literal["POSITIVE", "NEGATIVE", "INDETERMINE"]` |

## 3. Seuil d'abstention

- Points caractéristiques de la courbe (`python src/courbe_seuil.py`) :
  - Seuil 0.50 : 58 avis traités (100 %), exactitude 0.879, 7 erreurs, 0 envoyé à un humain.
  - Seuil 0.60 : 42 avis traités (72 %), exactitude 0.952, 2 erreurs, 16 envoyés à un humain.
  - Seuil 0.70 : 37 avis traités (64 %), exactitude 1.000, 0 erreur, 21 envoyés à un humain.
- Seuil retenu : 0.60 ; part des avis envoyés à un humain : 28 % (16 avis sur 58).
- Justification : Le seuil de 0.60 permet de réduire le nombre d'erreurs de plus de 70 % (passage de 7 à 2 erreurs) tout en conservant une automatisation sur près des trois quarts des requêtes (72 %).

## 4. Jeu d'or

- Bilan (`python src/bilan_jeu_or.py`) : 15 prédictions justes, 3 abstentions (`INDETERMINE`), 2 erreurs franches déclarées en `xfail(strict=True)`.
- Ce que ces chiffres disent du modèle : Le modèle démontre une excellente précision sur les avis aux polarités explicites, mais révèle les limites inhérentes à l'architecture sac de mots face à la négation (*« Je ne recommande pas ce vendeur »* prise pour positive à cause du verbe « recommande ») et face à un lexique étranger aux données d'entraînement (*« Scénario ennuyeux, je me suis endormi avant la fin »*).

## 5. Outils statiques

- Remarques au départ : ruff a identifié 11 remarques de style et de bonnes pratiques (B904 pour les exceptions chaînées, F401 pour imports inutilisés, B905 sur les `zip(..., strict=True)`, E741 sur les noms de variables ambiguës). mypy n'a initialement levé aucune alerte car le retour de `predict()` était un simple `dict` non contraint.
- Parmi les défauts de la partie 2, combien ruff et mypy avaient-ils signalés ? Aucun des défauts de conception fonctionnelle (forme hétérogène des 422, fuite de message interne en cas de 500, abstention manquante sur vocabulaire inconnu) n'a été détecté par les outils d'analyse statique seule.
- Conclusion : L'analyse statique (ruff, mypy) est indispensable pour garantir l'homogénéité du code et la robustesse des signatures, mais la vérification du comportement aux limites nécessite impérativement des tests unitaires ciblés, des tests aux frontières et des tests d'intégration simulant les défaillances réelles.
