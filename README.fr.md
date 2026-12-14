<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

[Agent Skills](https://agentskills.io) de UseSuno. Chaque dossier dans `skills/` est une skill.

| Skill | Ce qu'elle fait |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | Exporte vos morceaux Suno de 2026, via le connecteur Suno, dans le fichier qu'ouvre la page récapitulative Year in Sound. |

Installez une skill dans un agent de code (Claude Code, Codex, Cursor et d'autres) avec
`npx skills add UseSuno/skills --skill <name>`, ou toutes avec `npx skills add UseSuno/skills`.
Pour Claude (claude.ai, application de bureau), chaque skill existe aussi sous forme de zip dans [`dist/`](dist).

## year-in-sound

Exporte vos morceaux Suno de 2026, via le connecteur Suno (Suno MCP), dans `suno-2026-export.json` :
le fichier qu'ouvre la page récapitulative **Year in Sound**. Votre agent IA se contente d'appeler le connecteur ;
`export.py` fusionne les résultats, supprime les doublons, garde 2026 et vérifie que rien n'a été oublié.

Le fichier reste chez vous. La page récapitulative le lit dans votre navigateur et ne l'envoie jamais en ligne.

### Ce qu'il vous faut

- Un agent IA capable d'exécuter du code (Claude, Claude Code, Codex, Cursor et d'autres).
- Le connecteur officiel de Suno (Suno MCP), `https://api.suno.com/mcp`. Il est en bêta : votre compte Suno doit y avoir été admis.
  Aucune clé d'API ni aucun autre téléchargement n'est nécessaire. N'utilisez pas de serveurs « Suno MCP » tiers.

### Connecter Suno

- **Claude** (claude.ai, application de bureau) : Customize › Connectors › + › Add custom connector. Nommez-le `Suno`,
  saisissez `https://api.suno.com/mcp`, connectez-le, identifiez-vous sur Suno et autorisez l'accès. Ouvrez une nouvelle conversation.
- **Claude Code** : lancez `claude mcp add --transport http suno https://api.suno.com/mcp`, puis `/mcp` dans une session pour vous identifier.
- **Autres agents** : ajoutez un serveur MCP HTTP avec la même adresse dans leurs paramètres.

Si vous sautez cette étape, la skill vérifie d'abord le connecteur : un agent capable d'ajouter des serveurs MCP l'ajoute et vous demande
de vous identifier ; tout autre agent vous explique comment le connecter et s'arrête.

Voir le guide de Suno : [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### L'utiliser

**Demandez simplement (sans installation).** Envoyez à votre agent :

> Exporte mon Suno 2026 pour Year in Sound avec le connecteur Suno.
> 1. Télécharge le dossier de la skill sur https://github.com/UseSuno/skills/tree/main/skills/year-in-sound (SKILL.md et export.py) et suis les étapes de son SKILL.md.
> 2. Si tu n'es pas encore connecté au connecteur Suno (Suno MCP, https://api.suno.com/mcp), commence par l'étape 0 de SKILL.md : ajoute-le toi-même si tu peux et demande-moi de m'identifier et d'autoriser l'accès ; sinon, explique-moi comment le connecter et arrête-toi.
> 3. Une fois terminé, donne-moi le fichier suno-2026-export.json.

**L'installer dans Claude** (claude.ai, application de bureau) : activez l'exécution de code dans les paramètres, téléchargez
[`dist/year-in-sound.zip`](dist/year-in-sound.zip), puis dans la barre latérale choisissez Plugins › Add › Upload plugin
(ancienne interface : Customize › Skills). Dans une nouvelle conversation, dites « Utilise la skill year-in-sound pour exporter mon Suno 2026. »

**L'installer dans un agent de code** (Claude Code, Codex, Cursor et d'autres) :

```
npx skills add UseSuno/skills --skill year-in-sound
```

### Ce qu'elle lit et conserve

- `account-me` une fois : seuls votre nom affiché, votre identifiant (handle) et le lien de votre avatar sont conservés.
- `library-list` : id, date, titre, visibilité, aimé ou non, écoutes, j'aime, commentaires, durée, modèle, type, style et lien de pochette de chaque morceau.
- Uniquement des outils en lecture seule. Rien n'est créé, aimé, publié ni modifié, et rien n'est envoyé nulle part.
- L'export ne contient pas les paroles : la page récapitulative omet ses scènes de paroles. L'extension de navigateur Backup Manager for Suno exporte aussi les paroles.

### Fichiers

- `skills/year-in-sound/SKILL.md` : les étapes pour l'agent (24 tranches d'un demi-mois lues en parallèle).
- `skills/year-in-sound/export.py` : construit le fichier ; uniquement la bibliothèque standard de Python 3.
- `dist/year-in-sound.zip` : le même dossier, compressé pour l'envoyer à Claude.
- `tests/skill_export_check.py` : exécute `export.py` sur une bibliothèque simulée (morceaux inventés).
