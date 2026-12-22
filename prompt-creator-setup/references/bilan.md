# Le bilan

Un skill personnel vieillit : les modèles changent, la personne aussi. Le bilan garde le meilleur et retire le reste. Il se lance à la main (« /prompt-creator bilan »), idéalement une fois par semaine ; le gabarit contient déjà la marche à suivre.

## Où garder la trace
- **Rien à installer (défaut)** : au moment du bilan, l'IA relit les conversations de la semaine, si elle y a accès.
- **Tableau ou document** relié par un connecteur : une ligne par usage exigeant. Colonnes : date · demande · livrable et IA visée · corrections (ses mots) · ce qui a coincé · bien · mal · voulu en plus · vu ou non. Les trois avant-dernières sont pour elle seule.
- **Mémoire de l'IA** : une ligne par leçon, pas par usage.

Jamais d'information sensible dans la trace.

## Automatiser, si elle le veut et si l'outil sait planifier
Une tâche planifiée ne voit souvent ni les anciennes conversations ni la discussion d'origine : elle exige donc un tableau ou un document. Montre le prompt avant de créer la tâche. À adapter :

```
Prépare le bilan de la semaine de mon skill prompt-creator. Je ne suis pas là pendant que tu travailles : ne modifie rien.
1. Lis [[LIEN OU IDENTIFIANT DE LA TRACE]], lignes non vues. S'il est illisible, dis-le en première ligne et arrête-toi.
2. Envoie-moi un récap court : une ligne par usage, ce qui semble avoir marché, ce qui a coincé en citant mes mots, puis deux ou trois questions précises dont la réponse n'est pas dans la trace. N'invente rien et ne te note pas toi-même.
3. Quand je réponds, note mon avis dans la trace. Propose une ou deux retouches du skill au plus, seulement pour ce qui s'est répété ou que je demande. Une retouche remplace ou raccourcit une règle.
Aucune ligne nouvelle : dis-le en une phrase.
```
