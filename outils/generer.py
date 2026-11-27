"""Génère les versions OpenCode, Codex (AGENTS.md) et ChatGPT/Claude.ai
à partir des agents Claude Code du dossier agents/.

Lancer depuis la racine du dépôt :  python outils/generer.py
"""
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
AGENTS = sorted((RACINE / "agents").glob("enosh-*.md"))
ORCHESTRATION = (RACINE / "skills" / "equipe-enosh" / "SKILL.md")


def lire(chemin: Path):
    """Sépare l'en-tête (frontmatter) et le corps d'un fichier agent."""
    texte = chemin.read_text(encoding="utf-8")
    _, entete, corps = texte.split("---", 2)
    champs = {}
    for ligne in entete.strip().splitlines():
        cle, _, valeur = ligne.partition(":")
        champs[cle.strip()] = valeur.strip()
    return champs, corps.strip()


def ecrire(chemin: Path, contenu: str):
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(contenu.rstrip() + "\n", encoding="utf-8", newline="\n")


def main():
    agents = [(c, *lire(c)) for c in AGENTS]
    _, orchestration = lire(ORCHESTRATION)

    # 1. OpenCode : un fichier par agent, en mode sous-agent
    for chemin, champs, corps in agents:
        ecrire(
            RACINE / "opencode" / "agent" / chemin.name,
            f"---\ndescription: {champs['description']}\nmode: subagent\n---\n\n{corps}",
        )

    # 2. ChatGPT / Claude.ai : un texte à coller par agent
    for chemin, champs, corps in agents:
        ecrire(RACINE / "prompts" / chemin.with_suffix(".txt").name, corps)

    # 3. Équipe complète en un seul message (IA sans sous-agents)
    roles = "\n\n".join(
        f"===== {champs['name']} =====\n{corps}" for _, champs, corps in agents
    )
    equipe = (
        "Tu vas jouer l'équipe Enosh : 9 spécialistes qui travaillent ensemble sur mes projets.\n"
        "Quand j'écris « Enosh N : ma demande », tu réponds uniquement en tant qu'Enosh N.\n"
        "Quand j'écris « Équipe Enosh : ma demande », Enosh 7 fait d'abord le plan, puis chaque "
        "Enosh utile intervient à son tour, avec un titre « Enosh N » au-dessus de sa partie.\n"
        "Ici, il n'y a pas de dossier .enosh/ : les rapports s'écrivent directement dans la conversation.\n"
        "Enosh 9 n'intervient que si je le demande. Réponds en français simple.\n\n"
        f"{roles}"
    )
    ecrire(RACINE / "prompts" / "00-equipe-complete.txt", equipe)

    # 4. Codex (et tout outil qui lit AGENTS.md)
    ecrire(
        RACINE / "AGENTS.md",
        "# Équipe Enosh — instructions pour Codex et les agents qui lisent AGENTS.md\n\n"
        "Ce projet utilise l'équipe Enosh : 9 rôles spécialisés. Quand l'utilisateur écrit "
        "« Enosh N : … », adopte exactement le rôle d'Enosh N décrit plus bas. Quand il écrit "
        "« Équipe Enosh : … », suis le déroulé d'orchestration, en jouant les rôles l'un après "
        "l'autre. Les rôles se passent le relais par les fichiers du dossier `.enosh/` du projet.\n\n"
        "## Orchestration\n\n"
        + orchestration.split("\n", 2)[2].strip()
        + "\n\n## Les 9 rôles\n\n"
        + "\n\n".join(f"### {champs['name']}\n\n{corps}" for _, champs, corps in agents),
    )
    print(f"{len(agents)} agents générés pour OpenCode, Codex, ChatGPT et Claude.ai")


if __name__ == "__main__":
    main()
