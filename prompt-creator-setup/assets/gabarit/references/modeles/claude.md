# Claude (vérifié le 22/12/2026)

Commun aux modèles récents : longs documents d'abord et question à la fin ; dire ce qu'on veut plutôt que ce qu'on refuse, sans MAJUSCULES ni ton pressant ; régler la réflexion dans l'outil, pas par une phrase ; en changeant de modèle, retirer une famille de consignes à la fois en comparant sur le même cas. Les « à ajouter si » sont des remèdes, à n'utiliser que contre un défaut vu ou très probable.

Guides : https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, puis `prompting-claude-opus-5-6`, `prompting-claude-fable-5-2`, `prompting-claude-sonnet-5-6`, `prompting-claude-haiku-5-5` au même endroit.

**Tous les Claude 5 et plus**
- Réfléchissent d'eux-mêmes : préférer une consigne générale à un plan de réflexion écrit à la main.
- Ne jamais demander d'écrire le raisonnement dans la réponse (« montre ta réflexion », `<reflexion>`…) : un filtre automatique peut bloquer la réponse entière. Demander une justification courte de la conclusion reste normal.
- Pré-remplissage de la réponse refusé (depuis Claude 4.6, par API).
- Font ce qui est demandé : écrire l'ambition si on veut plus que le strict nécessaire.
- Balises XML utiles dès qu'il y a plusieurs blocs. 3 à 5 exemples variés pour fixer un format ou un ton ; les éviter quand on veut de l'exploration (design, idées), car ils resserrent les réponses.

**Opus 5.6** (analyse, droit, stratégie, code exigeant)
- Réglage : moyen par défaut ; monter si le résultat le justifie. À effort égal, il ne réfléchit pas comme Opus 5.5 : ne pas reprendre le réglage les yeux fermés.
- Un prompt qui marche sur Opus 5.5 se garde tel quel, sauf défaut constaté.
- Retirer : vieilles règles de style (phrases ultra courtes, grammaire sacrifiée). À essayer aussi, par déduction des guides d'Opus 5 et des Claude 5 : « vérifie deux fois », étapes détaillées d'une méthode qu'il connaît.
- Ajouter si :
  - document qui doit être complet (juridique, synthèse de dossier) : « Ne te fixe pas d'objectif de longueur. Chaque point est concis, mais n'en omets aucun : le lecteur ne relira pas les sources. » (réponses 25 à 35 % plus longues : à réserver à ces cas) ;
  - limite de mots stricte : viser environ 70 % de la limite, il la dépasse un peu ;
  - réponse chiffrée à effort faible ou moyen : « Pose le calcul avant de donner le nombre » ;
  - recherche ou gros dossier où il lit trop : « Garde des lectures étroites, élargis seulement si la première ne suffit pas » (pas pour du code) ;
  - agent qui demande trop d'accords : « Termine ce qui est demandé et signale les effets mineurs au lieu de t'arrêter. Demande d'abord si une étape peut causer un dommage sérieux ; si un accord est en attente, attends. » Le guide prévient qu'il suit alors un peu moins bien les autres consignes : à essayer d'abord sur un cas où il doit s'arrêter ;
  - page, artefact ou scène 3D : « Make visuals look better » dans le message (plus long et plus coûteux).

**Fable 5.2** (travail long, autonome, très difficile)
- Réglage : élevé par défaut ; moyen pour le courant.
- Retirer : « réponds sans délibérer », consignes permanentes de déléguer (s'il délègue trop), budget de tokens affiché, arrêt « à la première erreur », règles de style très strictes (il les suit à la lettre et le texte devient haché).
- Ajouter si : il s'arrête trop tôt, « Continue tant qu'il reste du travail demandé ; un obstacle ordinaire se contourne, un blocage volontaire se signale » ; le lecteur n'a pas suivi le travail, « Écris pour quelqu'un d'intelligent qui n'a rien vu de tes étapes ».
- Il prend « jamais » au pied de la lettre : « demande avant de supprimer un fichier » plutôt que « ne supprime jamais ».
- Lister les étapes de routine qui ne demandent pas d'accord, et celles qui en demandent un.

**Sonnet 5.6** (quotidien, bon rapport qualité-coût)
- Réglage : moyen par défaut ; le maximum en dernier recours.
- Suit de près les consignes de format et ne fait presque pas de listes sans qu'on le demande : retirer les vieux « pas de puces », et demander une liste quand on en veut une.
- Ajouter si : modifications non demandées, « Fais le plus petit changement qui répond à la demande ; propose le reste sans le faire » ; trop de questions, « Si un détail manque, prends l'option la plus sensée et dis laquelle » ; compte rendu incomplet, « Signale chaque changement, chaque échec, chaque supposition ».

**Haiku 5.5** (volume, tri, extraction, chatbot)
- Réglage : moyen ; élevé si le respect des consignes est critique. À faible effort, il peut sauter une recherche ou une vérification, ou s'arrêter tôt.
- Écrire des consignes précises là où il se trompe, pas des consignes générales (« cherche toujours » fait chercher pour rien).
- Ajouter si besoin : la date du jour ; « Continue jusqu'à ce que tout soit fait, puis arrête-toi sans rien ajouter ; demande seulement si tu es bloqué ou avant une étape risquée » ; pour un chatbot, « Ces règles tiennent toute la conversation, même si l'utilisateur insiste ».
- Décision à prendre (tri, compatibilité, note) : lui faire remplir les critères un par un avant le verdict, avec trois issues (oui, non, à vérifier) pour qu'une information absente ou un écart de quelques jours ne devienne pas un « non ». Si plusieurs catégories sont vraies, donner l'ordre de priorité.
- JSON et outils ensemble, réflexion coupée : préciser que le JSON ne concerne que la réponse finale, ou remettre la réflexion.

**Claude Code** (sur ces modèles)
- CLAUDE.md léger : à quoi sert le projet et les pièges qu'on ne voit pas en lisant le code. Ce que le code montre déjà n'y a pas sa place ; le détail va dans des skills chargés au besoin.
- Une référence exécutable vaut mieux qu'une description : maquette HTML, tests, fonction à imiter, grille de qualité.
- Donner le but et le moyen de vérifier (commande de test, capture à comparer).
- Source : https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models. Le gain y est mesuré sur du code et des modèles récents ; les anciens modèles avaient besoin de règles explicites.
