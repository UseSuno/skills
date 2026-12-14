<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · **Magyar** · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

A UseSuno [Agent Skills](https://agentskills.io) gyűjteménye. A `skills/` alatti minden mappa egy-egy skill.

| Skill | Mit csinál |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | A Suno csatlakozón keresztül exportálja a 2026-os Suno-dalaidat abba a fájlba, amelyet a Year in Sound évösszegző oldal megnyit. |

Egy skillt kódoló ügynökbe (Claude Code, Codex, Cursor és mások) a
`npx skills add UseSuno/skills --skill <name>` paranccsal telepíthetsz, az összeset a `npx skills add UseSuno/skills` paranccsal.
Claude-hoz (claude.ai, asztali alkalmazás) minden skill zipként is megtalálható a [`dist/`](dist) mappában.

## year-in-sound

A Suno csatlakozón (Suno MCP) keresztül exportálja a 2026-os Suno-dalaidat a `suno-2026-export.json` fájlba:
ezt nyitja meg a **Year in Sound** évösszegző oldal. Az AI-ügynököd csak meghívja a csatlakozót;
az `export.py` egyesíti az eredményeket, kiszűri az ismétlődéseket, megtartja a 2026-os dalokat, és ellenőrzi, hogy semmi sem maradt ki.

A fájl nálad marad. Az évösszegző oldal a böngésződben olvassa be, és soha nem tölti fel.

### Amire szükséged van

- Egy kódot futtatni képes AI-ügynök (Claude, Claude Code, Codex, Cursor és mások).
- A Suno hivatalos csatlakozója (Suno MCP), `https://api.suno.com/mcp`. Béta állapotú: a Suno-fiókodnak jóváhagyást kell kapnia hozzá.
  Nem kell API-kulcs, és semmi mást sem kell letölteni. Ne használj harmadik féltől származó „Suno MCP” szervereket.

### A Suno csatlakoztatása

- **Claude** (claude.ai, asztali alkalmazás): Customize › Connectors › + › Add custom connector. Add neki a `Suno` nevet,
  írd be a `https://api.suno.com/mcp` címet, csatlakoztasd, jelentkezz be a Sunóba, és engedélyezd. Kezdj új csevegést.
- **Claude Code**: futtasd a `claude mcp add --transport http suno https://api.suno.com/mcp` parancsot, majd egy munkamenetben a `/mcp` paranccsal jelentkezz be.
- **Más ügynökök**: a beállításaikban adj hozzá egy HTTP MCP-szervert ugyanezzel a címmel.

Ha ezt kihagyod, a skill először ellenőrzi a csatlakozót: az az ügynök, amely tud MCP-szervert hozzáadni, hozzáadja, és megkér,
hogy jelentkezz be; minden más ügynök elmondja, hogyan csatlakoztasd, és leáll.

Lásd a Suno útmutatóját: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### Használat

**Csak kérd meg (telepítés nélkül).** Küldd el az ügynöködnek:

> Exportáld a Suno 2026-omat a Year in Soundhoz a Suno csatlakozóval.
> 1. Töltsd le a skill mappáját innen: https://github.com/UseSuno/skills/tree/main/skills/year-in-sound (SKILL.md és export.py), és kövesd a benne lévő SKILL.md lépéseit.
> 2. Ha még nem csatlakozol a Suno csatlakozóhoz (Suno MCP, https://api.suno.com/mcp), kezdd a SKILL.md 0. lépésével: ha tudod, add hozzá magad, és kérj meg, hogy jelentkezzek be és engedélyezzem; ha nem, mondd el, hogyan csatlakoztassam, és állj meg.
> 3. Ha kész, add át nekem a suno-2026-export.json fájlt.

**Telepítés a Claude-ba** (claude.ai, asztali alkalmazás): kapcsold be a kódfuttatást a beállításokban, töltsd le a
[`dist/year-in-sound.zip`](dist/year-in-sound.zip) fájlt, majd az oldalsávon válaszd a Plugins › Add › Upload plugin lehetőséget
(régebbi felület: Customize › Skills). Egy új csevegésben írd: „Használd a year-in-sound skillt a Suno 2026-om exportálásához.”

**Telepítés kódoló ügynökbe** (Claude Code, Codex, Cursor és mások):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### Mit olvas be és mit tart meg

- `account-me` egyszer: csak a megjelenített neved, a felhasználóneved (handle) és az avatarod linkje marad meg.
- `library-list`: minden dal azonosítója, dátuma, címe, láthatósága, hogy kedvelted-e, lejátszásai, kedvelései, hozzászólásai, hossza, modellje, típusa, stílusa és borítólinkje.
- Csak olvasó eszközök. Semmi sem jön létre, nem kap kedvelést, nem lesz közzétéve vagy módosítva, és semmi sem kerül el sehová.
- Az export nem tartalmaz dalszövegeket: az évösszegző oldal kihagyja a dalszöveges jeleneteket. A Backup Manager for Suno böngészőbővítmény a dalszövegeket is exportálja.

### Fájlok

- `skills/year-in-sound/SKILL.md`: az ügynök lépései (24 félhavi szakasz, párhuzamosan beolvasva).
- `skills/year-in-sound/export.py`: elkészíti a fájlt; csak a Python 3 standard könyvtárát használja.
- `dist/year-in-sound.zip`: ugyanez a mappa, a Claude-ba való feltöltéshez csomagolva.
- `tests/skill_export_check.py`: lefuttatja az `export.py`-t egy szimulált könyvtáron (kitalált dalokkal).
