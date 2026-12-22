# GPT-6.3 Astra (ChatGPT, Codex ; vérifié le 22/12/2026)

Commun aux modèles récents : longs documents d'abord et question à la fin ; dire ce qu'on veut plutôt que ce qu'on refuse, sans MAJUSCULES ni ton pressant ; régler la réflexion dans l'outil, pas par une phrase ; en changeant de modèle, retirer une famille de consignes à la fois en comparant sur le même cas. Les « à ajouter si » sont des remèdes, à n'utiliser que contre un défaut vu ou très probable.

Guide : https://developers.openai.com/api/docs/guides/latest-model
- Réglage : garder le niveau de réflexion habituel.
- Garder le prompt existant et retirer une à une les consignes larges de format, de style de code et de design. Garder les formats dont on dépend.
- Écrire : résultat voulu, public et but du message, limites, comment vérifier, quoi faire si une partie bloque (« termine le reste et explique »).
- Lui faire demander avant de remplacer le résultat demandé par un autre.
- Message tiré de notes internes : nommer le destinataire, et demander de laisser de côté les délibérations.
- Il peut défendre son raisonnement : « Si je conteste, évalue l'argument avant de changer d'avis. »
- Problème très difficile : raisonnement persistant, jusqu'à 24 h (décrit pour l'API ; disponibilité dans ChatGPT à vérifier).
