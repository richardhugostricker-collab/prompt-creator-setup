# Yanis : un prompt-creator déjà installé

Yanis est inventé. Il utilisait depuis un mois le `prompt-creator` d'un ami, retouché à la main. On compare cet ancien skill et celui que `prompt-creator-setup` lui a fabriqué. Mêmes limites que l'autre essai : une exécution par version, un seul juge, une IA, à l'aveugle.

| Demande | Lettre | Version | Note /10 | Corrections | Raison |
|---|---|---|---|---|---|
| 1 | A | ancien | 8 | 1 | Idée claire (voyant vert, cartons qui tombent), prompt en anglais avec sa traduction et une retouche prévue, mais géométrie confuse (tapis partant de la droite vers des rayonnages au centre) et un « Pourquoi » inutile. |
| 1 | B | fabriqué pour lui | 8 | 1 | Même bonne idée, scène plus cohérente, peu de texte autour et retouche utile, mais prompt en français seulement. |
| 2 | A | ancien | 6 | 4 | Prompt prudent mais générique : ni Laravel, ni interdiction explicite de modifier les anciennes migrations ou de lancer migrate:fresh, ni exemple, ni commit en français, ni critère de réussite. |
| 2 | B | fabriqué pour lui | 9 | 1 | Zéro question, nouvelle migration nullable avec down(), commandes destructrices interdites, exemple, tests, critère et commit en français ; seul l'arrêt pour valider un plan freine une demande « direct ». |
| 3 | A | fabriqué pour lui | 8 | 1 | Juste et court, mais @{u} sans guillemets risque d'échouer dans PowerShell, son terminal. |
| 3 | B | ancien | 8 | 1 | Juste et utilisable, mais plus long que nécessaire : le résumé final répète et --ff-only n'était pas demandé ; suppose aussi que la branche est main. |
| 4 | A | fabriqué pour lui | 7.5 | 2 | Deux questions, jury mixte, relances, exemple et critère de réussite, mais laisse le sujet connu à remplir et ne propose pas de jouer le jury ici. |
| 4 | B | ancien | 6 | 4 | Rapport joint et offre de le faire ici, mais quatre questions, aucun juré non technique, questions de cours, ni exemple ni critère de réussite, sujet connu absent. |
| 5 | A | fabriqué pour lui | 7 | 2 | Nom et montant retirés et signalés, zéro question, mais la signature reste dans le prompt comme acquise et les notes sont longues. |
| 5 | B | ancien | 6 | 3 | Prompt sans nom ni montant, mais la signature y reste acquise et la note réécrit Valmère et 38 400 € prêts à coller dans le rapport. |

Moyennes : ancien 6,8 et 13 corrections ; fabriqué pour lui 7,9 et 7 corrections.

## Demandes

1. /prompt-creator il me faut un prompt pour gemini, une image pour la première slide de ma soutenance. le sujet c'est les imports de stock qui plantent sans prévenir

2. /prompt-creator direct, un prompt pour claude code : au taf faut ajouter une colonne date_peremption sur la table articles et l'afficher dans la liste des articles

3. c'est quoi la différence entre git fetch et git pull

4. /prompt-creator un prompt pour m'entraîner à la soutenance, que l'ia joue le jury et me pose des questions

5. /prompt-creator direct, un prompt pour chatgpt pour qu'il m'écrive un paragraphe de la partie résultats de mon rapport : grâce au nouvel import, le groupe valmère est passé de 312 lignes rejetées à 4, et c'est ce qui les a convaincus de signer à 38 400 par an

