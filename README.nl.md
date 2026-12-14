<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · **Nederlands** · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

[Agent Skills](https://agentskills.io) van UseSuno. Elke map onder `skills/` is één skill.

| Skill | Wat het doet |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | Exporteert je Suno-nummers van 2026 via de Suno-connector naar het bestand dat de terugblikpagina Year in Sound opent. |

Installeer één skill in een coding-agent (Claude Code, Codex, Cursor en andere) met
`npx skills add UseSuno/skills --skill <name>`, of allemaal met `npx skills add UseSuno/skills`.
Voor Claude (claude.ai, desktop) staat elke skill ook als zip in [`dist/`](dist).

## year-in-sound

Exporteert je Suno-nummers van 2026 via de Suno-connector (Suno MCP) naar `suno-2026-export.json`:
het bestand dat de terugblikpagina **Year in Sound** opent. Je AI-agent roept alleen de connector aan;
`export.py` voegt de resultaten samen, verwijdert dubbele nummers, houdt 2026 over en controleert of er niets is overgeslagen.

Het bestand blijft bij jou. De terugblikpagina leest het in je browser en uploadt het nooit.

### Wat je nodig hebt

- Een AI-agent die code kan uitvoeren (Claude, Claude Code, Codex, Cursor en andere).
- De officiële connector van Suno (Suno MCP), `https://api.suno.com/mcp`. Die is in bèta: je Suno-account moet ervoor zijn goedgekeurd.
  Je hebt geen API-sleutel en geen andere download nodig. Gebruik geen "Suno MCP"-servers van derden.

### Suno koppelen

- **Claude** (claude.ai, desktop): Customize › Connectors › + › Add custom connector. Noem hem `Suno`,
  vul `https://api.suno.com/mcp` in, maak verbinding, log in bij Suno en geef toestemming. Begin een nieuwe chat.
- **Claude Code**: voer `claude mcp add --transport http suno https://api.suno.com/mcp` uit en daarna `/mcp` in een sessie om in te loggen.
- **Andere agents**: voeg in hun instellingen een HTTP MCP-server met hetzelfde adres toe.

Sla je dit over, dan controleert de skill eerst de connector: een agent die MCP-servers kan toevoegen, voegt hem toe en vraagt je
in te loggen; elke andere agent legt uit hoe je hem koppelt en stopt.

Zie de handleiding van Suno: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### Gebruiken

**Gewoon vragen (zonder installatie).** Stuur je agent:

> Exporteer mijn Suno 2026 voor Year in Sound met de Suno-connector.
> 1. Download de skillmap op https://github.com/UseSuno/skills/tree/main/skills/year-in-sound (SKILL.md en export.py) en volg de stappen in die SKILL.md.
> 2. Als je nog niet met de Suno-connector (Suno MCP, https://api.suno.com/mcp) verbonden bent, begin dan bij stap 0 van SKILL.md: voeg hem zelf toe als dat kan en vraag mij in te loggen en toestemming te geven; zo niet, vertel me hoe ik hem koppel en stop.
> 3. Als je klaar bent, geef me het bestand suno-2026-export.json.

**Installeren in Claude** (claude.ai, desktop): zet code-uitvoering aan in de instellingen, download
[`dist/year-in-sound.zip`](dist/year-in-sound.zip) en kies dan in de zijbalk Plugins › Add › Upload plugin
(oudere indeling: Customize › Skills). Zeg in een nieuwe chat: "Gebruik de skill year-in-sound om mijn Suno 2026 te exporteren."

**Installeren in een coding-agent** (Claude Code, Codex, Cursor en andere):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### Wat het leest en bewaart

- `account-me` één keer: alleen je weergavenaam, handle en avatarlink worden bewaard.
- `library-list`: id, datum, titel, zichtbaarheid, of je het hebt geliket, aantal keer afgespeeld, likes, reacties, duur, model, type, stijl en coverlink van elk nummer.
- Alleen tools die lezen. Er wordt niets gemaakt, geliket, gepubliceerd of gewijzigd, en er wordt nergens iets naartoe gestuurd.
- De export bevat geen songteksten: de terugblikpagina laat de songtekstscènes weg. De browserextensie Backup Manager for Suno exporteert ook songteksten.

### Bestanden

- `skills/year-in-sound/SKILL.md`: de stappen voor de agent (24 halve maanden, parallel gelezen).
- `skills/year-in-sound/export.py`: maakt het bestand; alleen de standaardbibliotheek van Python 3.
- `dist/year-in-sound.zip`: dezelfde map, ingepakt om naar Claude te uploaden.
- `tests/skill_export_check.py`: draait `export.py` op een gesimuleerde bibliotheek (verzonnen nummers).
