# Un prompt-creator est déjà installé

Lis-le en entier (dossier du skill, ou fichier qu'elle joint si tu n'y as pas accès), puis vois dans quel cas tu es.

## Les trois cas
1. **Fabriqué pour elle** : il se termine par « Dernière mise à jour… » et ne parle de personne d'autre. Passe à « Mettre à jour » dans SKILL.md. Son prénom seul ne prouve rien : on le remplace souvent à la main dans le skill d'un ami.
2. **Reçu de quelqu'un, laissé tel quel** : il cite une autre personne, des skills qu'elle n'a pas, une école ou des projets qui ne sont pas les siens, ou il est neutre et général. C'est un point de départ, pas une description d'elle.
3. **Reçu puis retouché** : ses retouches disent ce qu'elle veut, le reste vient de l'ancien propriétaire. Garde l'**intention**, pas la phrase : une retouche écrite vite est souvent mal formulée (« 10 lignes max » peut viser le texte autour et amputer le livrable). Vérifie dans ses usages ce qu'elle visait.

Dans le doute, une seule question, posée avec la demande d'accord : « Ce prompt-creator, on te l'a donné ? Tu y as changé quelque chose ? »

## Ce qui vaut de l'or : elle s'en est déjà servie
Cherche `/prompt-creator` et « prompt-creator » dans ses conversations, avant toute autre recherche. Pour chaque usage : ce qu'elle voulait, si elle a répondu aux questions ou les a sautées, ce qu'elle a corrigé ensuite, si elle a repris le résultat. Tu sais alors ce que l'ancien fait bien pour elle et ce qui la gêne. Sans historique : « Qu'est-ce qui te plaît dedans ? Qu'est-ce qui t'agace ? »

Jamais utilisé : dis-toi que la forme ne lui convient peut-être pas (trop long, trop de questions, pas pensé à le lancer) et demande pourquoi.

## Construire
- Pars du gabarit, pas de l'ancien texte : les anciennes versions sont longues et contiennent des conseils généraux que les modèles récents n'ont plus besoin de lire.
- Reprends de l'ancien : ses retouches, et les comportements qu'elle a appréciés à l'usage. Une règle qui la gênait s'enlève, même si elle semblait sage.
- Rien de l'ancien propriétaire ne passe : prénom, école, projets, exemples, liens, tableaux, skills qu'elle n'a pas. Liste ces mots en lisant et vérifie avec `verifier.py --interdits`.
- N'écris pas de critique de la personne qui l'a donné. Ne modifie pas l'ancien : une copie lui est rendue à la livraison, elle peut y revenir.

## Montrer ce qui change
Avec le portrait, trois lignes : ce qu'on garde de l'ancien, ce qui s'en va, ce qui est nouveau.
