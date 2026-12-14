<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · **Dansk** · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

[Agent Skills](https://agentskills.io) fra UseSuno. Hver mappe under `skills/` er én skill.

| Skill | Hvad den gør |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | Eksporterer dine Suno-sange fra 2026 via Suno-connectoren til den fil, som opsummeringssiden Year in Sound åbner. |

Installer én skill i en kodeagent (Claude Code, Codex, Cursor og andre) med
`npx skills add UseSuno/skills --skill <name>`, eller dem alle med `npx skills add UseSuno/skills`.
Til Claude (claude.ai, desktop) ligger hver skill også som zip i [`dist/`](dist).

## year-in-sound

Eksporterer dine Suno-sange fra 2026 via Suno-connectoren (Suno MCP) til `suno-2026-export.json`:
den fil, som opsummeringssiden **Year in Sound** åbner. Din AI-agent kalder kun connectoren;
`export.py` samler resultaterne, fjerner dubletter, beholder 2026 og tjekker, at intet blev sprunget over.

Filen bliver hos dig. Opsummeringssiden læser den i din browser og uploader den aldrig.

### Det skal du bruge

- En AI-agent, der kan køre kode (Claude, Claude Code, Codex, Cursor og andre).
- Sunos officielle connector (Suno MCP), `https://api.suno.com/mcp`. Den er i beta: din Suno-konto skal være godkendt til den.
  Der kræves ingen API-nøgle og ingen anden download. Brug ikke "Suno MCP"-servere fra tredjeparter.

### Forbind Suno

- **Claude** (claude.ai, desktop): Customize › Connectors › + › Add custom connector. Kald den `Suno`,
  indtast `https://api.suno.com/mcp`, opret forbindelse, log ind på Suno og godkend. Start en ny chat.
- **Claude Code**: kør `claude mcp add --transport http suno https://api.suno.com/mcp`, og derefter `/mcp` i en session for at logge ind.
- **Andre agenter**: tilføj en HTTP MCP-server med samme adresse i deres indstillinger.

Springer du dette over, tjekker skillen først connectoren: en agent, der kan tilføje MCP-servere, tilføjer den og beder dig om
at logge ind; alle andre agenter fortæller dig, hvordan du forbinder den, og stopper.

Se Sunos vejledning: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### Brug den

**Bare spørg (ingen installation).** Send til din agent:

> Eksportér mit Suno 2026 til Year in Sound med Suno-connectoren.
> 1. Download skill-mappen på https://github.com/UseSuno/skills/tree/main/skills/year-in-sound (SKILL.md og export.py), og følg trinene i dens SKILL.md.
> 2. Hvis du ikke er forbundet til Suno-connectoren (Suno MCP, https://api.suno.com/mcp) endnu, så start med trin 0 i SKILL.md: tilføj den selv, hvis du kan, og bed mig logge ind og godkende den; ellers fortæl mig, hvordan jeg forbinder den, og stop.
> 3. Når du er færdig, så giv mig filen suno-2026-export.json.

**Installer den i Claude** (claude.ai, desktop): slå kodekørsel til i indstillingerne, download
[`dist/year-in-sound.zip`](dist/year-in-sound.zip), og vælg derefter Plugins › Add › Upload plugin i sidepanelet
(ældre layout: Customize › Skills). Sig i en ny chat: "Brug skillen year-in-sound til at eksportere mit Suno 2026."

**Installer den i en kodeagent** (Claude Code, Codex, Cursor og andre):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### Hvad den læser og gemmer

- `account-me` én gang: kun dit visningsnavn, dit brugernavn (handle) og linket til din avatar gemmes.
- `library-list`: id, dato, titel, synlighed, om du har liket den, afspilninger, likes, kommentarer, varighed, model, type, stil og coverlink for hver sang.
- Kun værktøjer, der læser. Intet bliver oprettet, liket, udgivet eller ændret, og intet bliver sendt nogen steder hen.
- Eksporten indeholder ingen sangtekster: opsummeringssiden udelader sine sangtekstscener. Browserudvidelsen Backup Manager for Suno eksporterer også sangtekster.

### Filer

- `skills/year-in-sound/SKILL.md`: trinene for agenten (24 halvmånedsperioder læst parallelt).
- `skills/year-in-sound/export.py`: bygger filen; kun Python 3's standardbibliotek.
- `dist/year-in-sound.zip`: den samme mappe, pakket til upload i Claude.
- `tests/skill_export_check.py`: kører `export.py` mod et simuleret bibliotek (opdigtede sange).
