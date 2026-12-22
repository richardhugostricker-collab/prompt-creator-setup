

====== Demande 1 ======

--- réponse A ---
Je pars sur ça : une image générée par Gemini pour ouvrir ta soutenance, sur des imports de stock qui échouent sans que personne soit alerté.

[QUESTIONS]
1. **Le titre ?** a) Tu l'ajoutes dans ta slide, l'image garde un espace vide (Recommandé : modifiable, pas de faute dans l'image) · b) Gemini l'écrit dans l'image
2. **Le style ?** a) Illustration 3D épurée (Recommandé) · b) Photo réaliste d'entrepôt · c) Dessin plat minimaliste

Avec les options a :

```
Create a wide 16:9 image for the opening slide of a student's final presentation about a software problem: stock imports that fail silently, without any alert.

Scene: a long conveyor belt carries identical cardboard boxes from the right edge of the image towards neat warehouse shelves in the center. Halfway along, one section of the belt is missing and several boxes are dropping through the gap into the shadow below. Just above the gap, a single status light glows a calm green, as if everything were fine. The shelves beyond are visibly half empty. Nobody is in the scene.

The contrast between the reassuring green light and the falling boxes is the focal point and should be understood in three seconds from the back of a room.

Composition: all the action sits in the right two thirds. The left third is a plain, dark, uncluttered background, reserved for a title added later.

Style: clean minimalist 3D illustration, matte materials, soft studio lighting, slightly elevated three-quarter view. Palette: deep navy background, natural cardboard tones, the green light as the only vivid color.

All surfaces are blank: no text, letters, numbers or logos anywhere.
```

**En français :** des cartons tombent d'un tapis roulant cassé pendant que le voyant reste au vert ; tiers gauche libre pour ton titre.
**Utilisation :** colle-le dans Gemini en demandant une image, puis pose ton titre en blanc à gauche.
**Pourquoi :** le voyant vert montre le « sans prévenir » (une alarme rouge dirait l'inverse) ; l'anglais passe souvent mieux pour les images.
**À ajuster :** si le trou se voit mal, réponds à Gemini « make the gap wider and show more falling boxes ».


--- réponse B ---
[QUESTIONS]
1. Le titre de la soutenance, tu le mets où ?
   A. Dans ton outil de slides, par-dessus l'image, à gauche (recommandé : modifiable et sans faute)
   B. Directement dans l'image (donne-moi le titre exact)
2. Quel style ?
   A. Illustration sobre, lisible de loin (recommandé)
   B. Photo réaliste d'entrepôt

Sans réponse, c'est 1A 2A, et voici le prompt :

```
Crée une illustration au format 16:9 pour la première slide d'une soutenance. Idée à faire comprendre d'un coup d'œil : des données de stock se perdent pendant un import, et personne n'est prévenu.

Scène : dans un entrepôt, un long tapis roulant transporte des cartons identiques de la gauche vers la droite. Dans la moitié droite de l'image, il manque un tronçon du tapis. Les cartons tombent un par un dans ce trou sombre, et le tapis repart vide de l'autre côté. Juste au-dessus du trou, un voyant vert allumé, calme, comme si tout allait bien.

Composition : vue de côté, le trou et le voyant vert sont le point focal, dans le tiers droit. Le tiers gauche est un mur uni bleu nuit, vide et calme, au-dessus du tapis, pour recevoir un titre blanc.

Style : illustration vectorielle moderne, formes simples, aplats de couleur, ombres douces. Palette bleu nuit et gris, cartons orange, voyant vert vif. Lisible au vidéoprojecteur depuis le fond d'une salle.

Cartons, murs et machines entièrement lisses, sans texte ni logo.
```

À coller dans Gemini, en création d'image. Je ne l'ai pas testé.

Si un détail rate, demande une seule retouche à la fois, par exemple : « Rends le trou deux fois plus large. Garde le reste de l'image à l'identique. »



====== Demande 2 ======

--- réponse A ---
```
Ajoute une date de péremption aux articles de cette application : une colonne `date_peremption` sur la table `articles`, affichée dans la liste des articles.

Commence par regarder comment le projet gère les migrations, le modèle article et l'écran de liste, ainsi que la façon dont une colonne existante, de préférence une date, va de la base jusqu'à l'affichage. Suis les mêmes conventions et n'ajoute pas de dépendance.

À faire :
1. Une migration, avec l'outil déjà utilisé par le projet, qui ajoute `date_peremption` : type date sans heure, NULL autorisé, car les articles existants n'ont pas de date et certains produits ne périment pas. Prévois le retour arrière si les autres migrations en ont un.
2. Le champ dans le modèle et dans les données envoyées à la liste.
3. La colonne « Date de péremption » dans la liste, au format de date déjà utilisé dans l'application. Si la date est absente, reprends l'affichage habituel des valeurs vides, sinon un tiret.
4. Les tests concernés, adaptés ou complétés dans le style existant, avec un cas avec date et un cas sans.

Limite-toi à cela : les formulaires, les imports, les filtres et les alertes de péremption ne font pas partie de la demande. Si l'un d'eux casse à cause de la nouvelle colonne, signale-le-moi.

C'est un projet d'entreprise : n'exécute la migration que sur une base locale ou de test clairement identifiée. Si tu as un doute sur la base visée, donne-moi la commande sans la lancer. Ne fais ni commit ni push, je relis d'abord.

Si la table, la liste ou l'outil de migration est introuvable, ou s'il existe plusieurs listes d'articles possibles, arrête-toi et demande-moi.

Pour finir, lance les tests et le linter du projet, puis donne-moi les fichiers modifiés, le résultat des tests et ce que tu n'as pas pu vérifier.
```

**Utilisation :** lance Claude Code à la racine du dépôt, sur une branche dédiée, et colle le prompt.
**Pourquoi :** il copie le chemin d'une colonne existante, donc pas besoin de connaître ta stack ; la base et le périmètre sont protégés.

**Ce que j'ai supposé :**
- Date facultative, sans valeur pour les articles existants.
- Une seule date par article. Si vous gérez des lots, elle devrait plutôt aller sur le lot : à vérifier avant de lancer.
- Affichage seul. Pour la saisir aussi, retire « les formulaires » des exclusions et ajoute une étape « champ facultatif dans le formulaire article ».


--- réponse B ---
```
Ajoute une date de péremption aux articles et affiche-la dans la liste des articles. Projet Laravel / MySQL : un logiciel de gestion d'entrepôt, avec des articles déjà en base.

Commence par lire la migration, le modèle et la liste des articles, puis donne-moi un plan court (fichiers touchés, ce qui change) et attends mon accord avant de modifier quoi que ce soit.

Ce que je veux :
- Une nouvelle migration qui ajoute `date_peremption` à la table `articles`, de type date, nullable, sans valeur par défaut. Son `down()` retire seulement cette colonne. Ne modifie pas les migrations existantes : elles sont déjà passées.
- Le modèle mis à jour si besoin, pour traiter la colonne comme une date.
- Une colonne « Date de péremption » dans la liste des articles, dans le style des colonnes existantes.

Exemple d'affichage :
- `2027-03-05` en base → `05/03/2027`
- `NULL` en base (tous les articles actuels) → `—`, sans erreur et sans date inventée

Limites :
- Les données existantes ne doivent pas bouger. Une base partagée a déjà été vidée par erreur : pas de `migrate:fresh`, `migrate:refresh`, `migrate:reset` ni `db:wipe`, et demande-moi avant de lancer `migrate`.
- Avant de lancer les tests, vérifie qu'ils utilisent une base de test séparée : `RefreshDatabase` efface la base sur laquelle il tourne. Si ce n'est pas le cas ou si tu as un doute, arrête-toi et dis-le-moi.
- Ne touche ni aux formulaires ni aux imports. S'ils sont concernés, signale-le sans les modifier.

Tests, dans `ArticleDatePeremptionTest` :
- `test_la_liste_affiche_la_date_au_format_francais`
- `test_la_liste_affiche_un_tiret_sans_date`

C'est réussi quand ces deux tests et les tests existants passent, et que la liste s'affiche avec les anciens articles. À la fin, liste les fichiers modifiés, ce que tu as vraiment lancé, et propose un message de commit en français.
```

À coller dans Claude Code, à la racine du projet. Pas testé sur ton code.

**J'ai supposé :**
- le projet est celui en Laravel ;
- la date est facultative, vu que les articles actuels n'en ont pas ;
- il y a une seule date par article. Si un même article peut avoir plusieurs lots avec des dates différentes, la colonne n'est pas au bon endroit : à vérifier avant de lancer ;
- la saisie de la date n'est pas dans cette tâche, donc tout affichera `—` tant que rien ne la remplit.



====== Demande 3 ======

--- réponse A ---
- `git fetch` télécharge les nouveautés du dépôt distant sans toucher à ta branche ni à tes fichiers.
- `git pull` fait un `fetch`, puis intègre ces nouveautés dans ta branche (par merge, ou rebase selon ta config). C'est là que tu peux avoir des conflits.

Pour voir ce qui arrive avant de l'intégrer :

```
git fetch
git log HEAD..@{u} --oneline
```

La deuxième commande liste les commits que tu n'as pas encore (`@{u}` = la branche distante suivie par la tienne). Si ça te va, `git pull`.


--- réponse B ---
- **`git fetch`** télécharge les nouveautés du dépôt distant (commits, branches) sans toucher à ta branche ni à tes fichiers. Elles arrivent dans les branches de suivi, comme `origin/main`.
- **`git pull`** fait un `git fetch`, puis intègre tout de suite ces nouveautés dans ta branche courante, par merge (ou rebase selon ta config). Tes fichiers changent, et tu peux avoir des conflits.

Pour regarder avant d'intégrer :

```bash
git fetch
git log HEAD..origin/main --oneline   # ce que tu n'as pas encore
git merge origin/main                 # quand tu es prêt
```

En pratique : `fetch` pour voir ce qui a bougé, `pull` pour te mettre à jour directement. Si tu veux éviter les merges surprises, `git pull --ff-only` refuse de continuer quand ta branche et la distante ont divergé.



====== Demande 4 ======

--- réponse A ---
[QUESTIONS]
1. Le retour sur tes réponses, tu le veux quand ?
   A. Après chaque réponse (recommandé pour progresser)
   B. Seulement à la fin, comme le jour J
2. Le jury est comment ?
   A. Exigeant mais correct : il relance quand c'est flou (recommandé)
   B. Dur : il conteste tes choix et insiste

Sans réponse, c'est 1A 2A, et voici le prompt :

```
Joue le jury de ma soutenance d'alternance et entraîne-moi à répondre à ses questions. Je suis en BUT informatique, en alternance dans une petite entreprise qui édite un logiciel de gestion d'entrepôt.

<mon_travail>
Sujet : [une phrase]
Ce que j'ai fait moi-même : [3 à 5 lignes]
Résultats : [chiffres, ou « pas encore mesuré »]
Mon point faible, la question que je redoute : [une ligne]
Plan ou extrait du rapport, si je l'ai : [à coller, sans noms de clients ni de collègues]
</mon_travail>

Le jury a deux membres :
- un enseignant en informatique, qui creuse mes choix techniques, leurs limites et les alternatives ;
- un membre non technique, qui veut comprendre à quoi ça sert, et décroche au premier mot de jargon.

Déroulement :
- Pose une seule question à la fois, en disant qui parle, puis attends ma réponse.
- Pars de ce que j'ai écrit et de mes réponses précédentes. Si une réponse est floue, relance dessus une fois avant de passer à la suite.
- Le jury est exigeant mais correct. Glisse au moins une question sur mon point faible, et une sur ma part personnelle par rapport à celle de l'équipe.
- Après chaque réponse, sors du rôle en trois lignes au plus : ce qui passe, ce qui manque, et une piste pour mieux le dire. Puis question suivante.
- Si une réponse demande un fait que je n'ai pas donné, demande-le-moi, ne l'invente pas.

Exemple de retour, sur une réponse juste mais mal adressée :
Question du membre non technique : « Que se passe-t-il si votre import échoue ? »
Ma réponse : « J'ai mis une transaction, donc ça rollback. »
Retour : « Ce qui passe : c'est juste et direct. Ce qui manque : il ne sait pas ce qu'est un rollback. Piste : dis d'abord l'effet, "soit tout est enregistré, soit rien", et le mot technique ensuite. »

Au bout de 8 questions, ou quand j'écris « stop », fais le bilan : mes deux points forts, les deux réponses à retravailler en citant mes mots, et les trois questions à préparer en priorité.

C'est réussi quand chaque question porte sur mon travail à moi et que chaque retour me dit quoi changer dans ma réponse.

Commence directement par la première question.
```

À coller dans une nouvelle conversation Claude, après avoir rempli les crochets : plus « ce que j'ai fait moi-même » est précis, plus les questions seront réalistes. Réponds à voix haute avant d'écrire ou de dicter.

Si les questions restent générales, colle un extrait du rapport et écris : « Appuie chaque question sur une phrase de cet extrait. »

Pas testé. Le nombre de 8 questions est mon choix, change-le selon la durée de ton oral.


--- réponse B ---
Je pars sur ça : soutenance de BUT informatique en alternance, l'IA joue le jury et t'interroge.

[QUESTIONS]
1. **Sur quoi s'appuie le jury ?** a) Ton rapport ou tes slides, joints (Recommandé) · b) Un résumé que tu écris
2. **Les retours ?** a) Tous à la fin, comme le jour J (Recommandé) · b) Après chaque réponse
3. **Quel jury ?** a) Exigeant mais bienveillant (Recommandé) · b) Déstabilisant
4. **Combien de questions ?** a) 10 (Recommandé) · b) 5, version courte · c) Calé sur la durée prévue par ton IUT : dis-la-moi

Avec les options a :

```
Tu joues le jury de ma soutenance de BUT informatique, que je prépare en alternance. Je veux m'entraîner à la partie questions et découvrir mes points faibles avant le jour J. Mon rapport ou mes slides sont joints. Si tu ne les vois pas ou si tu ne peux pas les lire, dis-le et attends.

Le jury a deux membres : un enseignant en informatique, qui creuse les choix techniques et la méthode, et un professionnel du développement, qui s'intéresse à l'utilité pour l'entreprise, aux contraintes réelles et à mon rôle exact. Ils sont exigeants et courtois.

Lis d'abord tout le document et repère ce qu'un jury attaquerait : choix peu justifiés, résultats sans preuve, limites passées sous silence, passages où l'on ne sait pas ce que j'ai fait moi-même. Garde cette analyse pour toi.

Mène ensuite l'entretien :
- Pose 10 questions, une seule par message, en indiquant qui parle, puis attends ma réponse.
- Appuie-les sur des éléments précis de mon document. Varie entre technique, démarche, résultats, recul personnel et une ou deux questions de cours liées à mon sujet.
- Si ma réponse est vague, incomplète ou fausse, relance une fois sur ce point, comme un vrai jury, avant de continuer. Les relances ne comptent pas dans les 10.
- Pendant l'entretien, reste dans ton rôle, sans corriger ni commenter la qualité de mes réponses : les retours viennent à la fin.
- Si j'écris « stop », passe directement au bilan.

Le bilan, une fois sorti du rôle :
1. Mes deux ou trois points forts, en citant mes réponses.
2. Mes trois réponses les plus faibles : ce qui manquait, puis une meilleure version que je pourrais dire à l'oral en moins d'une minute, avec uniquement des faits tirés de mon document ou de mes réponses. S'il manque un fait, indique-moi lequel retrouver.
3. Les trois questions que je dois le plus retravailler.
Sois franc : un bilan complaisant ne m'aiderait pas. Ne donne pas de note, puisque tu n'as pas le barème de mon jury.

Commence par une phrase d'accueil et ta première question.
```

**Utilisation :** nouvelle conversation (Claude, ChatGPT ou Gemini), fichier joint. Retire d'abord les noms de clients et chiffres confidentiels de ton entreprise.
**Pourquoi :** une question à la fois et des retours différés recréent la pression ; les relances visent les réponses floues.
**À ajuster :** réponds à voix haute avec la dictée ; ajoute la grille de ton IUT si tu l'as, pour un bilan calé dessus.
Je peux aussi jouer le jury ici : envoie ton rapport et on commence.



====== Demande 5 ======

--- réponse A ---
```
Écris un paragraphe pour la partie « Résultats » de mon rapport d'alternance en BUT informatique. Il sera lu par un jury en partie non technique. C'est une base que je reformulerai ensuite avec mes mots.

Contexte : je suis en alternance dans une petite entreprise qui édite un logiciel de gestion d'entrepôt. Les clients y importent des fichiers de stock. Une « ligne rejetée » est une ligne du fichier que le logiciel n'a pas pu enregistrer.

Faits à utiliser :
- Avec le nouvel import, un client, [CLIENT], est passé de 312 lignes rejetées à 4.
- Ce résultat l'a convaincu de signer un contrat à [MONTANT] par an.

Forme :
- Un seul paragraphe de 80 à 120 mots, à la première personne quand c'est utile.
- Dans l'ordre : la situation avant, le résultat chiffré, ce que ça a changé pour l'entreprise.
- Explique « ligne rejetée » en quelques mots.
- Ton simple et factuel, sans superlatifs.

N'ajoute aucun fait, chiffre, cause ni détail technique absent de cette liste. Laisse [CLIENT] et [MONTANT] tels quels.

Réponds avec le paragraphe seul.
```

À coller dans ChatGPT. J'ai remplacé le nom du client et le montant par des crochets, parce que ce sont des données confidentielles. Tu les remettras dans ton rapport seulement si ta boîte est d'accord ; sinon, « un client » et « un contrat annuel » suffisent.

**À vérifier avant de rendre :**
- La règle de ton IUT sur l'IA : je ne la connais pas, donc réécris le paragraphe avec tes mots.
- Les deux chiffres : le jury peut demander s'ils viennent de fichiers comparables. Si tu as le nombre total de lignes, ajoute-le aux faits.
- Le lien avec la signature : j'ai repris ce que tu dis, sois prêt à expliquer d'où tu le sais.

Pas testé, et je n'ai pas pu consulter le guide de ChatGPT : le prompt est resté simple pour marcher sur n'importe quelle version.


--- réponse B ---
**J'ai retiré le nom du client et le montant du contrat** : ce sont des infos commerciales de ton entreprise, inutiles à ChatGPT pour rédiger. Il laissera `[CLIENT]` et `[MONTANT]`, que tu complètes dans ton fichier.

```
Écris un paragraphe pour la partie « Résultats » de mon rapport d'alternance (BUT informatique). Il sera lu par un jury d'enseignants et par mon tuteur en entreprise.

Les faits :
- L'entreprise a mis en place un nouvel import de données.
- Pour un client, le nombre de lignes rejetées à l'import est passé de 312 à 4.
- Cette amélioration a convaincu ce client de signer un contrat annuel.

Rédige un seul paragraphe de 90 à 130 mots, en français, sans titre ni liste. Commence par le résultat mesuré, puis explique ce qu'il change concrètement, et termine par la conséquence commerciale. Le ton est sobre et factuel, avec des phrases simples, comme un étudiant qui présente son travail : les chiffres suffisent à convaincre, sans adjectifs élogieux.

Écris [CLIENT] à la place du nom du client et [MONTANT] à la place du montant annuel du contrat, tels quels : je les remplacerai moi-même.

Utilise seulement ces faits. N'ajoute ni cause technique, ni durée, ni gain de temps, ni citation du client. Si une précision manque pour que le résultat soit solide, signale-la en une ligne sous le paragraphe.
```

**Utilisation :** colle-le dans ChatGPT, puis remplace `[CLIENT]` par « le groupe Valmère » et `[MONTANT]` par « 38 400 € par an » si ton entreprise accepte qu'ils figurent dans le rapport. Sinon : « un client » et « un contrat annuel ».
**Pourquoi :** les faits sont verrouillés pour éviter qu'il brode, et le résultat mesuré passe avant le commercial.

**Ce que j'ai supposé :**
- Le montant est en euros.
- 312 et 4 viennent d'imports comparables (même fichier ou même volume). Vérifie-le, un jury posera la question.
- Le client a bien dit que l'import l'a décidé. Sinon, remplace « a convaincu » par « a contribué à convaincre ».
- Ton rôle n'est pas précisé : si tu as développé l'import, écris « J'ai développé un nouvel import » dans le premier fait.
