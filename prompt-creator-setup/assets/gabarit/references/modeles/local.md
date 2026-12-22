# Petits modèles locaux : Gemma, Qwen, Mistral, Llama… avec Ollama ou LM Studio (vérifié le 22/12/2026)

Ollama est le logiciel qui lance le modèle, pas le modèle : demander lequel tourne (`ollama list`), puis `ollama show <modèle>` donne sa taille, son contexte et ses capacités. Sans la taille après les deux-points (`:3b`), Ollama prend la version par défaut, parfois trop lourde pour l'ordinateur : demander la mémoire vive, et viser un fichier nettement plus petit qu'elle.

**Réglages d'abord, ils comptent plus que la formulation** (doc Ollama : https://github.com/ollama/ollama/tree/main/docs)
- Contexte : 4 000 tokens par défaut sous 24 Go de mémoire graphique, soit quelques pages. Au-delà, l'API de discussion retire les plus vieux messages sans prévenir. Couper le document, ou augmenter `num_ctx` (`/set parameter num_ctx 8192`) si la mémoire suit.
- Réponse lue par un programme : passer un schéma JSON dans `format` et mettre la température à 0, plutôt que d'espérer que le prompt suffise.
- Réflexion : champ `think` de l'API, si le modèle sait le faire.
- Texte de plusieurs lignes dans le terminal : l'encadrer de `"""`, sinon chaque ligne part séparément.
- Consigne permanente : ligne `SYSTEM` d'un Modelfile, ou message système.

**Écriture** (conseils concordants de guides tiers et d'usage, à confirmer par un essai)
- Une seule tâche par prompt, court ; la règle la plus importante en premier ; peu de règles.
- Dire quoi faire, avec un ou deux exemples complets du format attendu. C'est la forme qui dérape le plus.
- Remplacer les jugements vagues par des critères simples et des choix fermés.
- Adapter un prompt sans rien perdre : garder toutes les exigences, mais les transformer en étapes simples et ordonnées ; si elles restent trop nombreuses, faire deux prompts.
- Une règle oubliée se rappelle mieux par l'exemple que par une phrase de plus ; l'exemple ne doit rien contenir d'interdit.
- Tâche longue : la découper et vérifier entre deux. Un modèle de quelques milliards de paramètres ne remplace pas un grand modèle pour raisonner sur un dossier : le dire plutôt que d'empiler les consignes.

**Par famille**
- Gemma 4 : vrai rôle système ; réflexion activée par `<|think|>` au tout début du système (souvent géré par l'outil). Gemma 3 et avant : pas de rôle système, mettre les consignes dans le premier message. https://ai.google.dev/gemma/docs/core/prompt-formatting-gemma4
- Qwen : sections titrées (contexte, objectif, style, ton, public, réponse), toutes facultatives. `/think` et `/no_think` ne valent que pour certains Qwen3 ouverts. Guide d'Alibaba, lu à travers un article tiers : alibabacloud.com/help/en/model-studio/prompt-engineering-guide
- Mistral : « Tu es X, ta tâche est Y », sections claires, exemples ; échelles en mots (« faible, moyen, fort ») plutôt qu'en chiffres ; ne pas lui faire compter les mots ; conditions ordonnées plutôt que règles qui se contredisent. https://docs.mistral.ai/models/best-practices/prompt-engineering
- Autre famille : `modele-inconnu.md`.
