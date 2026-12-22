# S'adapter à un modèle sans fiche

But : savoir en quelques minutes comment parler à un modèle qu'on ne connaît pas, sans faire semblant de le connaître. Ce que tu crois savoir d'un modèle récent ou rare est souvent périmé : cherche avant d'écrire.

## 1. Savoir de quoi on parle
Nom exact, version, taille, et où il tourne : application, API, ordinateur. Beaucoup de noms cités sont ceux d'un outil et non d'un modèle (Ollama, LM Studio, Copilot, Perplexity, Cursor) : demande lequel est choisi dedans, ou prends celui par défaut et dis-le. Nom dicté ou mal orthographié : propose l'identification la plus probable. Vérifie tout de suite quelle est la version actuelle de cette famille, et laquelle est vraiment installée. Pour un modèle local, demande aussi la mémoire vive : elle décide de ce qui peut tourner.

Si un même prompt convient à tous les modèles possibles, écris-le pour le plus fragile et dis-le, plutôt que de bloquer sur une question.

## 2. Chercher, dans cet ordre
1. Le guide de prompting de l'éditeur (« <modèle> prompting guide »), en ouvrant la page elle-même.
2. La fiche du modèle : site de l'éditeur, Hugging Face, bibliothèque d'Ollama.
3. La doc de l'outil qui le lance, pour les limites et réglages réels.
4. Des retours d'utilisateurs datés, pour les défauts connus.

Trois ou quatre pages suffisent. Note pour chaque information : officiel, tiers, ou non trouvé. Sans accès au web, dis-le et passe à l'étape 4 avec un profil prudent.

## 3. Relever six traits
| Trait | Ce que ça change |
|---|---|
| Taille ou gamme | Dosage : but et limites pour un fort, consignes précises et exemples pour un petit |
| Réflexion intégrée, et comment on la règle | Pas de plan de raisonnement écrit s'il réfléchit seul |
| Contexte réellement disponible (pas le maximum annoncé) | Longueur du prompt et des documents |
| Rôle système accepté ou non | Où placer les consignes permanentes |
| Langues bien prises en charge | Langue du prompt et des exemples |
| Outils, format JSON imposé, images | Réglage à utiliser plutôt qu'une phrase |

Modèle « base » (sans « instruct » ou « chat ») : il complète un texte, il n'obéit pas à une consigne. Écris le début du document à continuer, ou conseille la version « instruct ».

## 4. Écrire, puis essayer
Pars du dosage de SKILL.md : modèle fort, ou petit, rapide ou local. En cas de doute, choisis le profil prudent : court, une tâche, format montré par un exemple, issue prévue si une information manque.

Essaie sur trois entrées : une normale, une limite, une à laquelle il devrait répondre « je ne sais pas ». Corrige une chose à la fois. Si tu n'as pas accès au modèle, donne ces trois entrées avec ce qu'une bonne réponse doit contenir, et demande qu'on te colle les sorties. Après deux corrections sans progrès, c'est sans doute le modèle ou le réglage : dis-le et propose mieux.

## 5. Garder la fiche
Prépare une fiche de 5 à 8 lignes : modèle et date, sources (officiel ou tiers), les six traits, à retirer, à ajouter, réglage, ce qui reste à vérifier. Un skill ne se modifie pas tout seul : donne la fiche à la personne, prête à ajouter dans `references/modeles/` lors du prochain bilan.
