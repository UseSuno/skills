<!-- Languages -->
**English** · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

[Agent Skills](https://agentskills.io) from UseSuno. Each folder under `skills/` is one skill.

| Skill | What it does |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | Exports your 2026 Suno songs, through the Suno connector, into the file the Year in Sound recap page opens. |

Install one skill in a coding agent (Claude Code, Codex, Cursor and others) with
`npx skills add UseSuno/skills --skill <name>`, or all of them with `npx skills add UseSuno/skills`.
For Claude (claude.ai, desktop), each skill is also packed as a zip in [`dist/`](dist).

## year-in-sound

Exports your 2026 Suno songs, through the Suno connector (Suno MCP), into `suno-2026-export.json`:
the file the **Year in Sound** recap page opens. Your AI agent only calls the connector;
`export.py` merges the results, removes duplicates, keeps 2026, and checks that nothing was skipped.

The file stays with you. The recap page reads it in your browser and never uploads it.

### What you need

- An AI agent that can run code (Claude, Claude Code, Codex, Cursor and others).
- Suno's official connector (Suno MCP), `https://api.suno.com/mcp`. It is in beta: your Suno account must be approved for it.
  No API key and no other download is needed. Do not use third-party "Suno MCP" servers.

### Connect Suno

- **Claude** (claude.ai, desktop): Customize › Connectors › + › Add custom connector. Name it `Suno`,
  enter `https://api.suno.com/mcp`, connect, sign in to Suno and approve. Start a new chat.
- **Claude Code**: run `claude mcp add --transport http suno https://api.suno.com/mcp`, then `/mcp` in a session to sign in.
- **Other agents**: add an HTTP MCP server with the same address in their settings.

If you skip this, the skill checks for the connector first: an agent that can add MCP servers adds it and asks you to
sign in; any other agent tells you how to connect it and stops.

See Suno's guide: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### Use it

**Just ask (no install).** Send your agent:

> Export my Suno 2026 for Year in Sound with the Suno connector.
> 1. Download the skill folder at https://github.com/UseSuno/skills/tree/main/skills/year-in-sound (SKILL.md and export.py) and follow the steps in its SKILL.md.
> 2. If you are not connected to the Suno connector (Suno MCP, https://api.suno.com/mcp) yet, start with step 0 of SKILL.md: add it yourself if you can and ask me to sign in and approve it; otherwise tell me how to connect it and stop.
> 3. When it is done, give me the suno-2026-export.json file.

**Install it in Claude** (claude.ai, desktop): turn on code execution in Settings, download
[`dist/year-in-sound.zip`](dist/year-in-sound.zip), then in the sidebar choose Plugins › Add › Upload plugin
(older layout: Customize › Skills). In a new chat say "Use the year-in-sound skill to export my Suno 2026."

**Install it in a coding agent** (Claude Code, Codex, Cursor and others):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### What it reads and keeps

- `account-me` once: only your display name, handle and avatar link are kept.
- `library-list`: id, date, title, visibility, liked, plays, likes, comments, duration, model, type, style and cover link of each song.
- Read-only tools only. Nothing is created, liked, published or changed, and nothing is sent anywhere.
- The export has no lyrics: the recap page leaves out its lyric scenes. The Backup Manager for Suno browser extension exports lyrics too.

### Files

- `skills/year-in-sound/SKILL.md`: the steps for the agent (24 half-month segments read in parallel).
- `skills/year-in-sound/export.py`: builds the file; Python 3 standard library only.
- `dist/year-in-sound.zip`: the same folder, packed for uploading to Claude.
- `tests/skill_export_check.py`: runs `export.py` against a simulated library (made-up songs).
