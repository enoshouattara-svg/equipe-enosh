# 🛠️ Équipe Enosh

**9 agents IA spécialisés qui construisent, attaquent, testent, sécurisent et expliquent tes applis et tes sites web.**
Fonctionne avec **Claude Code**, **Codex**, **OpenCode**, **ChatGPT** et **Claude.ai**.

> 🇬🇧 *A team of 9 specialised AI agents (backend, frontend, design, pentest, QA, security fixes, supervision, teacher, marketing) for Claude Code, Codex, OpenCode, ChatGPT and Claude.ai. Prompts are in French.*

---

## L'équipe

| Agent | Rôle | En une phrase |
|---|---|---|
| **Enosh 1** | Back-end | Serveur, base de données, API, connexion des utilisateurs |
| **Enosh 2** | Front-end | Pages, animations, version téléphone, accessibilité |
| **Enosh 3** | Web designer | Une identité visuelle unique pour chaque projet |
| **Enosh 4** | Pentesteur | Attaque ton logiciel **en local** et liste les failles, avec preuves |
| **Enosh 5** | Testeur | Teste tout et dit précisément ce qui ne marche pas |
| **Enosh 6** | Ingénieur sécurité | Corrige les failles d'Enosh 4 et renforce la sécurité |
| **Enosh 7** | Superviseur | Fait le plan, fait circuler l'info, valide ou fait recommencer |
| **Enosh 8** | Professeur | Explique le travail dans un PowerPoint de 5 diapos maximum |
| **Enosh 9** | Pub et présentations | Campagnes et pitchs, **uniquement sur demande** |

### Comment ils travaillent ensemble

```
Enosh 7 (plan)
   ├─ Enosh 3 (design) ─┐
   └─ Enosh 1 (back)  ──┴─► Enosh 2 (front) ─► Enosh 5 (tests)
                                                   │
             Enosh 4 (attaque) ─► Enosh 6 (corrige) ─► Enosh 4 (revérifie)
                                                   │
                                    Enosh 7 (contrôle) ─► Enosh 8 (cours)
```

Les agents se passent le relais par des fichiers dans un dossier `.enosh/` du projet (`00-plan.md`, `04-failles.md`, `05-tests.md`…).

**Règles de sécurité intégrées :** Enosh 4 n'attaque que des serveurs locaux (`localhost`), jamais un site en ligne. Aucun agent ne fait de commit, de push ou de publication sans ton accord.

---

## Installation

### Claude Code (recommandé : de vrais sous-agents)

```
/plugin marketplace add enoshouattara-svg/equipe-enosh
/plugin install equipe-enosh@equipe-enosh
```

Ensuite, dis simplement : *« Équipe Enosh : construis-moi une appli de réservation »* ou *« Enosh 4, attaque mon projet »*.

<details><summary>Installation manuelle</summary>

Copie `agents/*.md` dans `~/.claude/agents/` et `skills/equipe-enosh/` dans `~/.claude/skills/`.
</details>

### Codex (OpenAI)

Copie `AGENTS.md` :
- dans `~/.codex/AGENTS.md` pour tous tes projets ;
- ou à la racine d'un projet, pour ce projet seulement (si le projet a déjà un `AGENTS.md`, colle le contenu à la fin).

Puis écris : *« Enosh 5 : teste le projet »* ou *« Équipe Enosh : … »*.

### OpenCode

Copie le dossier `opencode/agent/` :
- dans `~/.config/opencode/agent/` pour tous tes projets ;
- ou dans `.opencode/agent/` à la racine d'un projet.

Puis appelle un agent avec `@enosh-4-pentesteur …`, ou laisse l'agent principal choisir.

### ChatGPT et Claude.ai (version web, même gratuite)

Ces IA n'ont pas de sous-agents : elles jouent les rôles l'une après l'autre.
- **Toute l'équipe :** colle le contenu de [`prompts/00-equipe-complete.txt`](prompts/00-equipe-complete.txt) au début d'une conversation, puis écris *« Enosh 3 : … »* ou *« Équipe Enosh : … »*.
- **Un seul agent :** colle le fichier `prompts/enosh-N-….txt` correspondant.
- **Avec les Projets** (ChatGPT Projects, Claude Projects) : ajoute le fichier aux fichiers du projet et écris dans les instructions : *« Suis le fichier 00-equipe-complete.txt »*. Plus besoin de le recoller à chaque conversation.

---

## Contribuer

Le texte de référence est dans `agents/`. Après une modification, régénère les versions des autres outils :

```
python outils/generer.py
```

Les idées, corrections et nouveaux agents sont les bienvenus (issues et pull requests).

⭐ **Si l'équipe Enosh t'aide, laisse une étoile au dépôt !**

## Licence

[MIT](LICENSE) © enoshouattara-svg
