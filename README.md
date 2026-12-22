# Prompt Creator Setup

**Construis ton propre Prompt Creator, réglé sur ta façon d'utiliser l'IA.**

*[English summary below](#english)*

La plupart des skills de prompting donnent les mêmes conseils à tout le monde. Les modèles récents les connaissent déjà. Ce qu'ils ne connaissent pas, c'est toi : tes domaines, tes outils, ce que tu corriges à chaque fois, ce que tu appelles un bon résultat.

`prompt-creator-setup` est un skill qui en fabrique un autre. Il regarde comment tu utilises l'IA, te pose quelques questions, puis génère **ton** skill `prompt-creator`.

## Ce qui se passe quand tu le lances

1. **Il demande ton accord** avant de lire tes conversations, sauf si tu l'as déjà donné en le lançant (« regarde mes chats »).
2. **Il observe** tes anciennes conversations : domaines, corrections, réussites. Sans historique, il se contente de questions.
3. **Il te montre ton portrait** et tu corriges ce qui est faux.
4. **Il pose quelques questions**, seulement sur ce qu'il n'a pas pu voir.
5. **Il génère ton skill**, avec deux à quatre spécialités, et l'essaie sur tes vraies demandes.
6. **Il évolue avec toi** : dis `/prompt-creator bilan` en fin de semaine pour garder le meilleur et retirer le reste.

## Tu as déjà un prompt-creator ?

Reçu d'un ami, ou installé il y a longtemps : ne désinstalle rien. Lance `/prompt-creator-setup`, il lit l'ancien, regarde comment tu t'en es servi, garde ce qui te va, retire ce qui parle de quelqu'un d'autre, et te rend une version qui prend sa place.

## Ce que ton Prompt Creator sait faire

- Écrire et améliorer des prompts, ou faire la tâche directement si c'est ce que tu préfères.
- **S'adapter au modèle visé** : il garde les fiches des IA que tu utilises, parmi Claude, GPT, Gemini, Muse, les petits modèles locaux (Ollama) et les générateurs d'images.
- **S'adapter à un modèle inconnu** : il se renseigne, relève six traits qui comptent, écrit, puis fait essayer.
- Se souvenir de tes erreurs passées sous forme de règles courtes, pas d'un règlement.

## Installation

Il faut un compte Claude avec l'exécution de code activée (Settings › Capabilities).

**claude.ai et application** : télécharge [`prompt-creator-setup.zip`](prompt-creator-setup.zip), puis Plugins › Add › Upload plugin. Si tu vois encore « Customize » : Customize › Skills › + › Create skill › Upload a skill.

**Claude Code** : copie le dossier `prompt-creator-setup` dans `~/.claude/skills/`.

Lance ensuite `/prompt-creator-setup`, ou dis « installe mon prompt creator ». Tu recevras un second fichier, ton `prompt-creator`, à installer de la même façon.

La recherche dans les anciennes conversations dépend de ton abonnement et de tes réglages. Sans elle, tout marche avec des questions. Le format des skills est ouvert, mais l'ensemble n'a été essayé qu'avec Claude.

## Ta vie privée

- Tout se passe dans ta propre conversation avec Claude. Le projet n'a ni serveur, ni compte, ni statistiques.
- La santé, l'argent, la famille, les opinions et les informations sur d'autres personnes sont laissés de côté.
- Avant de partager ton `prompt-creator` généré, relis-le : il parle de toi. Il peut contenir le nom de tes clients si tu l'as accepté : demande une version à partager. `scripts/verifier.py` signale les adresses, numéros et liens privés oubliés, mais ne reconnaît un nom que si tu le lui donnes avec `--interdits`.
- Lis toujours un skill avant de l'installer, celui-ci compris. Il contient du texte et un seul script Python, sans connexion réseau.

## Contenu

```
prompt-creator-setup/
├── SKILL.md                     le déroulé de l'installation
├── references/
│   ├── observer.md              quoi chercher dans l'historique, quoi laisser
│   ├── entretien.md             les questions, par priorité et par domaine
│   ├── deja-installe.md         quand un prompt-creator est déjà là
│   └── bilan.md                 le bilan de la semaine, à la main ou planifié
├── assets/gabarit/              la base du prompt-creator généré
│   ├── SKILL.gabarit.md
│   └── references/              une fiche par famille d'IA, modèle inconnu, techniques
└── scripts/verifier.py          contrôle le skill généré et crée l'archive
prompt-creator-setup.zip         le même dossier, prêt à installer
exemples/                        un prompt-creator généré, pour une personne inventée
essais/                          demandes, réponses et notes de l'essai ci-dessous
```

## Est-ce que ça sert à quelque chose ?

Petit essai à l'aveugle, décembre 2026, Claude Opus 5.6 : deux personnes inventées par une IA qui n'avait pas vu ce skill, six demandes, un seul juge (une IA aussi).

| Réponses | Note /10 | Corrections à faire, au total |
|---|---|---|
| Avec le `prompt-creator` généré pour la personne | 8,3 | 3 |
| Sans aucun skill | 5,7 | 16 |
| Avec le `prompt-creator` de quelqu'un d'autre | 4,8 | 21 |

À lire avec prudence : l'essai est petit, les personnes sont fictives, la version sans skill ne savait rien d'elles, et les skills testés venaient d'une version un peu antérieure à celle-ci. Second essai, avec quelqu'un qui utilisait déjà le `prompt-creator` d'un ami : 6,8 avec l'ancien, 7,9 avec le sien (5 demandes, corrections divisées par deux). L'écart est plus petit, et deux demandes sur cinq donnent la même note.

Ce que ces essais suggèrent : le skill écrit pour quelqu'un d'autre n'aide pas, le tien oui. Les données sont dans [`essais/`](essais/), refais-les et dis-nous.

## Limites connues

- Sur des demandes qui ne dépendent pas de toi, un modèle récent fait aussi bien sans skill. C'est pour cela que celui-ci ne contient presque aucun conseil général.
- Les fiches par modèle vieillissent. Chacune porte sa date, et le skill rouvre le guide officiel au bout de deux mois quand le prompt doit durer.

## Contribuer

Les ajouts les plus utiles : une fiche de modèle (avec la date et le lien du guide officiel), les questions d'un métier absent de `entretien.md`, ou le récit d'une installation qui s'est mal passée. Pas de conseils généraux de prompting : ils ont été retirés exprès.

Créé par Hugo Richard, avec Claude. Licence MIT.

---

## English

A skill that builds **your own** `prompt-creator` skill. With your permission it reviews how you have been using AI, shows you a portrait to correct, asks a few questions about what it could not see, then generates and tries a personal prompt-writing skill with two to four specialties. The generated skill adapts to the target model, including small local models and models it has never seen, and improves through a short weekly review.

Install `prompt-creator-setup.zip` from Plugins › Add › Upload plugin on claude.ai (code execution must be on), or copy the folder to `~/.claude/skills/` for Claude Code. Then run `/prompt-creator-setup`. The instructions are written in French; it answers and generates in your language. MIT licensed.
