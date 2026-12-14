<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · **Deutsch** · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

[Agent Skills](https://agentskills.io) von UseSuno. Jeder Ordner unter `skills/` ist ein Skill.

| Skill | Was er macht |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | Exportiert deine Suno-Songs aus 2026 über den Suno-Connector in die Datei, die die Rückblick-Seite Year in Sound öffnet. |

Einen Skill installierst du in einem Coding-Agenten (Claude Code, Codex, Cursor und andere) mit
`npx skills add UseSuno/skills --skill <name>`, alle mit `npx skills add UseSuno/skills`.
Für Claude (claude.ai, Desktop-App) liegt jeder Skill außerdem als ZIP in [`dist/`](dist).

## year-in-sound

Exportiert deine Suno-Songs aus 2026 über den Suno-Connector (Suno MCP) in `suno-2026-export.json`:
die Datei, die die Rückblick-Seite **Year in Sound** öffnet. Dein KI-Agent ruft nur den Connector auf;
`export.py` führt die Ergebnisse zusammen, entfernt Duplikate, behält 2026 und prüft, dass nichts ausgelassen wurde.

Die Datei bleibt bei dir. Die Rückblick-Seite liest sie in deinem Browser und lädt sie nie hoch.

### Was du brauchst

- Einen KI-Agenten, der Code ausführen kann (Claude, Claude Code, Codex, Cursor und andere).
- Den offiziellen Connector von Suno (Suno MCP), `https://api.suno.com/mcp`. Er ist in der Beta: Dein Suno-Konto muss dafür freigeschaltet sein.
  Kein API-Schlüssel und kein weiterer Download nötig. Verwende keine „Suno MCP“-Server von Drittanbietern.

### Suno verbinden

- **Claude** (claude.ai, Desktop-App): Customize › Connectors › + › Add custom connector. Nenne ihn `Suno`,
  gib `https://api.suno.com/mcp` ein, verbinde ihn, melde dich bei Suno an und erteile die Freigabe. Starte einen neuen Chat.
- **Claude Code**: Führe `claude mcp add --transport http suno https://api.suno.com/mcp` aus und dann `/mcp` in einer Sitzung, um dich anzumelden.
- **Andere Agenten**: Füge in ihren Einstellungen einen HTTP-MCP-Server mit derselben Adresse hinzu.

Wenn du das überspringst, prüft der Skill zuerst den Connector: Ein Agent, der MCP-Server hinzufügen kann, fügt ihn hinzu und bittet dich,
dich anzumelden; jeder andere Agent erklärt dir, wie du ihn verbindest, und hält an.

Siehe Sunos Anleitung: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### Verwenden

**Einfach fragen (ohne Installation).** Schick deinem Agenten:

> Exportiere mein Suno 2026 für Year in Sound mit dem Suno-Connector.
> 1. Lade den Skill-Ordner unter https://github.com/UseSuno/skills/tree/main/skills/year-in-sound herunter (SKILL.md und export.py) und folge den Schritten in seiner SKILL.md.
> 2. Falls du noch nicht mit dem Suno-Connector (Suno MCP, https://api.suno.com/mcp) verbunden bist, beginne mit Schritt 0 der SKILL.md: Füge ihn selbst hinzu, wenn du kannst, und bitte mich, mich anzumelden und ihn freizugeben; andernfalls erkläre mir, wie ich ihn verbinde, und hör auf.
> 3. Wenn du fertig bist, gib mir die Datei suno-2026-export.json.

**In Claude installieren** (claude.ai, Desktop-App): Schalte in den Einstellungen die Codeausführung ein, lade
[`dist/year-in-sound.zip`](dist/year-in-sound.zip) herunter und wähle dann in der Seitenleiste Plugins › Add › Upload plugin
(ältere Oberfläche: Customize › Skills). Sag in einem neuen Chat: „Nutze den Skill year-in-sound, um mein Suno 2026 zu exportieren.“

**In einem Coding-Agenten installieren** (Claude Code, Codex, Cursor und andere):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### Was gelesen und behalten wird

- `account-me` einmal: Nur dein Anzeigename, dein Handle und der Link zu deinem Avatar werden behalten.
- `library-list`: ID, Datum, Titel, Sichtbarkeit, ob von dir geliked, Wiedergaben, Likes, Kommentare, Dauer, Modell, Typ, Stil und Cover-Link jedes Songs.
- Nur lesende Tools. Nichts wird erstellt, geliked, veröffentlicht oder geändert, und nichts wird irgendwohin gesendet.
- Der Export enthält keine Songtexte: Die Rückblick-Seite lässt ihre Songtext-Szenen weg. Die Browsererweiterung Backup Manager for Suno exportiert auch Songtexte.

### Dateien

- `skills/year-in-sound/SKILL.md`: die Schritte für den Agenten (24 Halbmonats-Abschnitte, parallel gelesen).
- `skills/year-in-sound/export.py`: erstellt die Datei; nur die Standardbibliothek von Python 3.
- `dist/year-in-sound.zip`: derselbe Ordner, gepackt zum Hochladen in Claude.
- `tests/skill_export_check.py`: führt `export.py` mit einer simulierten Bibliothek (erfundene Songs) aus.
