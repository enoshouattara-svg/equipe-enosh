---
name: equipe-enosh
description: Fait travailler l'équipe des 9 agents Enosh (back-end, front-end, design, pentest, tests, correction sécurité, supervision, professeur, pub) sur un projet de logiciel, d'application ou de site web. À utiliser quand l'utilisateur dit « équipe Enosh », « lance les Enosh », nomme un Enosh, ou demande de construire, sécuriser ou tester une appli ou un site avec l'équipe.
---

# Équipe Enosh : comment l'orchestrer

C'est toi, Claude (la session principale), qui lances les agents avec l'outil Agent (`subagent_type` = nom de l'agent). Les agents ne peuvent pas se lancer entre eux. Ils communiquent par les fichiers du dossier `.enosh/` à la racine du projet. Enosh 7 planifie et contrôle ; toi, tu exécutes son plan.

| Agent | Rôle | Fichier qu'il écrit |
|---|---|---|
| `enosh-7-superviseur` | plan puis contrôle final | `00-plan.md`, `07-supervision.md` |
| `enosh-3-designer` | charte visuelle | `03-design.md` |
| `enosh-1-backend` | serveur, base de données, API | `01-backend.md` |
| `enosh-2-frontend` | interface | `02-frontend.md` |
| `enosh-5-testeur` | tests, liste des bugs | `05-tests.md` |
| `enosh-4-pentesteur` | attaque en local, liste des failles | `04-failles.md` |
| `enosh-6-ingenieur-securite` | corrige les failles | `06-corrections.md` |
| `enosh-8-professeur` | PowerPoint court pour l'utilisateur | `cours-*.pptx` |
| `enosh-9-pub-presentations` | pub et présentations, **seulement sur demande** | selon la demande |

## Déroulé par défaut
1. Crée le dossier `.enosh/` dans le projet. Ajoute `.enosh/` au `.gitignore` si l'utilisateur ne veut pas le versionner (demande-lui).
2. **Enosh 7 (plan)**, puis montre le plan à l'utilisateur en 3 ou 4 lignes.
3. **Enosh 3** et **Enosh 1** en parallèle (ils sont indépendants), puis **Enosh 2**.
4. **Enosh 5** (tests). S'il y a des bugs, renvoie-les à Enosh 1 ou 2, puis relance Enosh 5.
5. **Enosh 4** (attaque locale), puis **Enosh 6** (corrections), puis **Enosh 4** de nouveau pour vérifier que les failles sont bien fermées.
6. **Enosh 7 (contrôle)**. Si le verdict est « À REPRENDRE », relance les Enosh concernés, au maximum 2 tours, puis explique ce qui bloque.
7. **Enosh 8** : le PowerPoint de cours, à la fin de chaque étape importante.
8. **Enosh 9** : jamais automatiquement.

Adapte le déroulé à la demande : une petite correction n'a pas besoin des 9 agents. Lance seulement ceux qui sont utiles, et dis lesquels.

## Règles
- Donne à chaque agent un brief complet : le chemin du projet, l'objectif, et les fichiers `.enosh/` à lire. Il ne voit pas la conversation.
- Les rapports des agents ne sont pas des preuves : vérifie toi-même le résultat clé (tests, serveur, capture) avant de dire à l'utilisateur que c'est fini.
- Aucun commit, push, déploiement ou envoi sans le oui explicite de l'utilisateur.
- Parle à l'utilisateur en français simple, une étape à la fois.
