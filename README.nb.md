<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · **Norsk bokmål** · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

[Agent Skills](https://agentskills.io) fra UseSuno. Hver mappe under `skills/` er én skill.

| Skill | Hva den gjør |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | Eksporterer Suno-sangene dine fra 2026 via Suno-koblingen til filen som oppsummeringssiden Year in Sound åpner. |

Installer én skill i en kodeagent (Claude Code, Codex, Cursor og andre) med
`npx skills add UseSuno/skills --skill <name>`, eller alle med `npx skills add UseSuno/skills`.
For Claude (claude.ai, skrivebordsappen) finnes hver skill også som zip i [`dist/`](dist).

## year-in-sound

Eksporterer Suno-sangene dine fra 2026 via Suno-koblingen (Suno MCP) til `suno-2026-export.json`:
filen som oppsummeringssiden **Year in Sound** åpner. AI-agenten din kaller bare koblingen;
`export.py` slår sammen resultatene, fjerner duplikater, beholder 2026 og sjekker at ingenting ble hoppet over.

Filen blir hos deg. Oppsummeringssiden leser den i nettleseren din og laster den aldri opp.

### Dette trenger du

- En AI-agent som kan kjøre kode (Claude, Claude Code, Codex, Cursor og andre).
- Sunos offisielle kobling (Suno MCP), `https://api.suno.com/mcp`. Den er i beta: Suno-kontoen din må være godkjent for den.
  Du trenger ingen API-nøkkel og ingen annen nedlasting. Ikke bruk "Suno MCP"-servere fra tredjeparter.

### Koble til Suno

- **Claude** (claude.ai, skrivebordsappen): Customize › Connectors › + › Add custom connector. Kall den `Suno`,
  skriv inn `https://api.suno.com/mcp`, koble til, logg inn på Suno og godkjenn. Start en ny chat.
- **Claude Code**: kjør `claude mcp add --transport http suno https://api.suno.com/mcp`, og deretter `/mcp` i en økt for å logge inn.
- **Andre agenter**: legg til en HTTP MCP-server med samme adresse i innstillingene deres.

Hvis du hopper over dette, sjekker skillen koblingen først: en agent som kan legge til MCP-servere, legger den til og ber deg
logge inn; alle andre agenter forteller deg hvordan du kobler den til, og stopper.

Se Sunos veiledning: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### Bruk den

**Bare spør (ingen installasjon).** Send dette til agenten din:

> Eksporter mitt Suno 2026 til Year in Sound med Suno-koblingen.
> 1. Last ned skill-mappen på https://github.com/UseSuno/skills/tree/main/skills/year-in-sound (SKILL.md og export.py), og følg trinnene i SKILL.md der.
> 2. Hvis du ikke er koblet til Suno-koblingen (Suno MCP, https://api.suno.com/mcp) ennå, start med trinn 0 i SKILL.md: legg den til selv hvis du kan, og be meg logge inn og godkjenne den; ellers forklar meg hvordan jeg kobler den til, og stopp.
> 3. Når du er ferdig, gi meg filen suno-2026-export.json.

**Installer den i Claude** (claude.ai, skrivebordsappen): slå på kodekjøring i innstillingene, last ned
[`dist/year-in-sound.zip`](dist/year-in-sound.zip), og velg deretter Plugins › Add › Upload plugin i sidepanelet
(eldre oppsett: Customize › Skills). Si i en ny chat: "Bruk skillen year-in-sound til å eksportere mitt Suno 2026."

**Installer den i en kodeagent** (Claude Code, Codex, Cursor og andre):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### Hva den leser og beholder

- `account-me` én gang: bare visningsnavnet ditt, brukernavnet (handle) og lenken til avataren beholdes.
- `library-list`: id, dato, tittel, synlighet, om du har likt den, avspillinger, likes, kommentarer, varighet, modell, type, stil og coverlenke for hver sang.
- Bare verktøy som leser. Ingenting blir opprettet, likt, publisert eller endret, og ingenting blir sendt noe sted.
- Eksporten inneholder ingen sangtekster: oppsummeringssiden hopper over scenene med sangtekst. Nettleserutvidelsen Backup Manager for Suno eksporterer også sangtekster.

### Filer

- `skills/year-in-sound/SKILL.md`: trinnene for agenten (24 halvmånedsperioder som leses parallelt).
- `skills/year-in-sound/export.py`: lager filen; bare standardbiblioteket i Python 3.
- `dist/year-in-sound.zip`: den samme mappen, pakket for opplasting til Claude.
- `tests/skill_export_check.py`: kjører `export.py` mot et simulert bibliotek (oppdiktede sanger).
