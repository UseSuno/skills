<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · **Svenska** · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

[Agent Skills](https://agentskills.io) från UseSuno. Varje mapp under `skills/` är en skill.

| Skill | Vad den gör |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | Exporterar dina Suno-låtar från 2026 via Suno-kopplingen till filen som sammanfattningssidan Year in Sound öppnar. |

Installera en skill i en kodagent (Claude Code, Codex, Cursor med flera) med
`npx skills add UseSuno/skills --skill <name>`, eller alla med `npx skills add UseSuno/skills`.
För Claude (claude.ai, datorappen) finns varje skill också som zip-fil i [`dist/`](dist).

## year-in-sound

Exporterar dina Suno-låtar från 2026 via Suno-kopplingen (Suno MCP) till `suno-2026-export.json`:
filen som sammanfattningssidan **Year in Sound** öppnar. Din AI-agent anropar bara kopplingen;
`export.py` slår ihop resultaten, tar bort dubbletter, behåller 2026 och kontrollerar att inget hoppades över.

Filen stannar hos dig. Sammanfattningssidan läser den i din webbläsare och laddar aldrig upp den.

### Det här behöver du

- En AI-agent som kan köra kod (Claude, Claude Code, Codex, Cursor med flera).
- Sunos officiella koppling (Suno MCP), `https://api.suno.com/mcp`. Den är i beta: ditt Suno-konto måste vara godkänt för den.
  Ingen API-nyckel och ingen annan nedladdning behövs. Använd inte "Suno MCP"-servrar från tredje part.

### Anslut Suno

- **Claude** (claude.ai, datorappen): Customize › Connectors › + › Add custom connector. Döp den till `Suno`,
  ange `https://api.suno.com/mcp`, anslut, logga in på Suno och godkänn. Starta en ny chatt.
- **Claude Code**: kör `claude mcp add --transport http suno https://api.suno.com/mcp` och sedan `/mcp` i en session för att logga in.
- **Andra agenter**: lägg till en HTTP MCP-server med samma adress i deras inställningar.

Om du hoppar över det här kontrollerar skillen kopplingen först: en agent som kan lägga till MCP-servrar lägger till den och ber dig
logga in; andra agenter berättar hur du ansluter den och stannar.

Se Sunos guide: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### Använd den

**Fråga bara (ingen installation).** Skicka till din agent:

> Exportera mitt Suno 2026 för Year in Sound med Suno-kopplingen.
> 1. Ladda ner skill-mappen på https://github.com/UseSuno/skills/tree/main/skills/year-in-sound (SKILL.md och export.py) och följ stegen i dess SKILL.md.
> 2. Om du inte är ansluten till Suno-kopplingen (Suno MCP, https://api.suno.com/mcp) än, börja med steg 0 i SKILL.md: lägg till den själv om du kan och be mig logga in och godkänna den; annars berätta hur jag ansluter den och stanna.
> 3. När du är klar, ge mig filen suno-2026-export.json.

**Installera i Claude** (claude.ai, datorappen): slå på kodkörning i inställningarna, ladda ner
[`dist/year-in-sound.zip`](dist/year-in-sound.zip) och välj sedan Plugins › Add › Upload plugin i sidofältet
(äldre layout: Customize › Skills). Säg i en ny chatt: "Använd skillen year-in-sound för att exportera mitt Suno 2026."

**Installera i en kodagent** (Claude Code, Codex, Cursor med flera):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### Vad den läser och sparar

- `account-me` en gång: bara ditt visningsnamn, ditt användarnamn (handle) och länken till din profilbild sparas.
- `library-list`: id, datum, titel, synlighet, gillad av dig, spelningar, gillningar, kommentarer, längd, modell, typ, stil och omslagslänk för varje låt.
- Bara läsverktyg. Inget skapas, gillas, publiceras eller ändras, och inget skickas någonstans.
- Exporten innehåller inga låttexter: sammanfattningssidan hoppar över sina låttextscener. Webbläsartillägget Backup Manager for Suno exporterar även låttexter.

### Filer

- `skills/year-in-sound/SKILL.md`: stegen för agenten (24 halvmånadsperioder som läses parallellt).
- `skills/year-in-sound/export.py`: bygger filen; bara Python 3:s standardbibliotek.
- `dist/year-in-sound.zip`: samma mapp, packad för uppladdning till Claude.
- `tests/skill_export_check.py`: kör `export.py` mot ett simulerat bibliotek (påhittade låtar).
