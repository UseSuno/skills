<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · **Čeština** · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

[Agent Skills](https://agentskills.io) od UseSuno. Každá složka v `skills/` je jeden skill.

| Skill | Co dělá |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | Přes konektor Suno vyexportuje vaše skladby ze Suno za rok 2026 do souboru, který otevírá stránka s ročním přehledem Year in Sound. |

Jeden skill nainstalujete do programovacího agenta (Claude Code, Codex, Cursor a další) příkazem
`npx skills add UseSuno/skills --skill <name>`, všechny příkazem `npx skills add UseSuno/skills`.
Pro Claude (claude.ai, desktopová aplikace) je každý skill také zabalený jako zip v [`dist/`](dist).

## year-in-sound

Přes konektor Suno (Suno MCP) vyexportuje vaše skladby ze Suno za rok 2026 do `suno-2026-export.json`:
souboru, který otevírá stránka s přehledem **Year in Sound**. Váš AI agent jen volá konektor;
`export.py` spojí výsledky, odstraní duplicity, ponechá rok 2026 a zkontroluje, že se nic nevynechalo.

Soubor zůstává u vás. Stránka s přehledem ho čte ve vašem prohlížeči a nikdy ho nenahrává.

### Co potřebujete

- AI agenta, který umí spouštět kód (Claude, Claude Code, Codex, Cursor a další).
- Oficiální konektor Suno (Suno MCP), `https://api.suno.com/mcp`. Je v betě: váš účet Suno pro něj musí být schválený.
  Nepotřebujete API klíč ani nic dalšího stahovat. Nepoužívejte servery „Suno MCP“ od třetích stran.

### Připojte Suno

- **Claude** (claude.ai, desktopová aplikace): Customize › Connectors › + › Add custom connector. Pojmenujte ho `Suno`,
  zadejte `https://api.suno.com/mcp`, připojte ho, přihlaste se do Suno a schvalte přístup. Začněte nový chat.
- **Claude Code**: spusťte `claude mcp add --transport http suno https://api.suno.com/mcp` a pak se v relaci přihlaste příkazem `/mcp`.
- **Ostatní agenti**: v jejich nastavení přidejte HTTP MCP server se stejnou adresou.

Pokud tento krok přeskočíte, skill nejdřív zkontroluje konektor: agent, který umí přidávat MCP servery, ho přidá a požádá vás
o přihlášení; jakýkoli jiný agent vám řekne, jak ho připojit, a zastaví se.

Viz návod Suno: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### Použití

**Prostě požádejte (bez instalace).** Pošlete svému agentovi:

> Vyexportuj moje Suno 2026 pro Year in Sound pomocí konektoru Suno.
> 1. Stáhni složku skillu z https://github.com/UseSuno/skills/tree/main/skills/year-in-sound (SKILL.md a export.py) a postupuj podle kroků v jejím SKILL.md.
> 2. Pokud ještě nejsi připojený ke konektoru Suno (Suno MCP, https://api.suno.com/mcp), začni krokem 0 v SKILL.md: pokud můžeš, přidej ho sám a požádej mě o přihlášení a schválení; jinak mi řekni, jak ho připojit, a zastav se.
> 3. Až budeš hotový, dej mi soubor suno-2026-export.json.

**Instalace do Claude** (claude.ai, desktopová aplikace): v nastavení zapněte spouštění kódu, stáhněte
[`dist/year-in-sound.zip`](dist/year-in-sound.zip) a pak v postranním panelu zvolte Plugins › Add › Upload plugin
(starší rozložení: Customize › Skills). V novém chatu napište: „Použij skill year-in-sound k exportu mého Suno 2026.“

**Instalace do programovacího agenta** (Claude Code, Codex, Cursor a další):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### Co čte a co uchovává

- `account-me` jednou: uchová se jen vaše zobrazované jméno, uživatelské jméno (handle) a odkaz na avatar.
- `library-list`: id, datum, název, viditelnost, zda se vám líbí, počet přehrání, lajky, komentáře, délka, model, typ, styl a odkaz na obal každé skladby.
- Jen nástroje pro čtení. Nic se nevytváří, nelajkuje, nezveřejňuje ani nemění a nic se nikam neposílá.
- Export neobsahuje texty písní: stránka s přehledem vynechá scény s texty. Rozšíření prohlížeče Backup Manager for Suno exportuje i texty.

### Soubory

- `skills/year-in-sound/SKILL.md`: kroky pro agenta (24 půlměsíčních úseků čtených souběžně).
- `skills/year-in-sound/export.py`: vytvoří soubor; jen standardní knihovna Pythonu 3.
- `dist/year-in-sound.zip`: stejná složka, zabalená pro nahrání do Claude.
- `tests/skill_export_check.py`: spustí `export.py` nad simulovanou knihovnou (vymyšlené skladby).
