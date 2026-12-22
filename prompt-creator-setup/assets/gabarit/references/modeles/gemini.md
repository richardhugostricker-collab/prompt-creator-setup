# Gemini (4 Argon, 3.8 Flash, application Gemini ; vérifié le 22/12/2026)

Commun aux modèles récents : longs documents d'abord et question à la fin ; dire ce qu'on veut plutôt que ce qu'on refuse, sans MAJUSCULES ni ton pressant ; régler la réflexion dans l'outil, pas par une phrase ; en changeant de modèle, retirer une famille de consignes à la fois en comparant sur le même cas. Les « à ajouter si » sont des remèdes, à n'utiliser que contre un défaut vu ou très probable.

Guides : https://ai.google.dev/gemini-api/docs/prompting-strategies et https://ai.google.dev/gemini-api/docs/gemini-3. Ils parlent surtout de Gemini 3. Celui d'Argon (https://aistudio.google.com/learn/gemini-4-argon-developer-guide) n'a été lu qu'en extrait : à rouvrir pour un prompt durable.
- Court, direct, sans formule persuasive : Gemini 3 sur-analyse les prompts compliqués conçus pour d'anciens modèles.
- Contraintes essentielles, rôle et format tout au début ; documents ensuite ; question à la fin, reliée par « À partir des informations ci-dessus… ».
- Un seul système de séparation dans tout le prompt (balises ou titres Markdown).
- Google conseille toujours quelques exemples, au format identique, sans en abuser.
- Répond brièvement par défaut : demander explicitement du détail ou un ton de conversation.
- Pour coller aux sources : « Réponds seulement à partir des documents fournis ; si l'information n'y est pas, dis-le. » Sujet récent : donner la date du jour et activer la recherche Google.
- Argon sur une longue tâche : lui faire d'abord confirmer qu'il a les accès et compris le but, puis le laisser aller au bout.
