<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · **Română** · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

[Agent Skills](https://agentskills.io) de la UseSuno. Fiecare folder din `skills/` este un skill.

| Skill | Ce face |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | Exportă melodiile tale Suno din 2026, prin conectorul Suno, în fișierul pe care îl deschide pagina de rezumat Year in Sound. |

Instalează un skill într-un agent de programare (Claude Code, Codex, Cursor și alții) cu
`npx skills add UseSuno/skills --skill <name>`, sau pe toate cu `npx skills add UseSuno/skills`.
Pentru Claude (claude.ai, aplicația desktop), fiecare skill este disponibil și ca zip în [`dist/`](dist).

## year-in-sound

Exportă melodiile tale Suno din 2026, prin conectorul Suno (Suno MCP), în `suno-2026-export.json`:
fișierul pe care îl deschide pagina de rezumat **Year in Sound**. Agentul tău AI doar apelează conectorul;
`export.py` combină rezultatele, elimină duplicatele, păstrează anul 2026 și verifică să nu fi fost omis nimic.

Fișierul rămâne la tine. Pagina de rezumat îl citește în browserul tău și nu îl încarcă niciodată.

### De ce ai nevoie

- Un agent AI care poate rula cod (Claude, Claude Code, Codex, Cursor și alții).
- Conectorul oficial Suno (Suno MCP), `https://api.suno.com/mcp`. Este în beta: contul tău Suno trebuie să fie aprobat pentru el.
  Nu ai nevoie de cheie API și nici de altă descărcare. Nu folosi servere „Suno MCP” de la terți.

### Conectează Suno

- **Claude** (claude.ai, aplicația desktop): Customize › Connectors › + › Add custom connector. Denumește-l `Suno`,
  introdu `https://api.suno.com/mcp`, conectează-l, autentifică-te în Suno și aprobă. Începe o conversație nouă.
- **Claude Code**: rulează `claude mcp add --transport http suno https://api.suno.com/mcp`, apoi `/mcp` într-o sesiune ca să te autentifici.
- **Alți agenți**: adaugă în setările lor un server MCP HTTP cu aceeași adresă.

Dacă sari peste acest pas, skillul verifică mai întâi conectorul: un agent care poate adăuga servere MCP îl adaugă și îți cere
să te autentifici; orice alt agent îți spune cum să-l conectezi și se oprește.

Vezi ghidul Suno: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### Cum îl folosești

**Doar cere (fără instalare).** Trimite-i agentului tău:

> Exportă-mi Suno 2026 pentru Year in Sound cu conectorul Suno.
> 1. Descarcă folderul skillului de la https://github.com/UseSuno/skills/tree/main/skills/year-in-sound (SKILL.md și export.py) și urmează pașii din SKILL.md-ul lui.
> 2. Dacă nu ești încă conectat la conectorul Suno (Suno MCP, https://api.suno.com/mcp), începe cu pasul 0 din SKILL.md: adaugă-l singur dacă poți și cere-mi să mă autentific și să-l aprob; altfel, spune-mi cum să-l conectez și oprește-te.
> 3. Când ai terminat, dă-mi fișierul suno-2026-export.json.

**Instalează-l în Claude** (claude.ai, aplicația desktop): activează execuția de cod în setări, descarcă
[`dist/year-in-sound.zip`](dist/year-in-sound.zip), apoi în bara laterală alege Plugins › Add › Upload plugin
(aspect mai vechi: Customize › Skills). Într-o conversație nouă spune „Folosește skillul year-in-sound ca să-mi exporți Suno 2026.”

**Instalează-l într-un agent de programare** (Claude Code, Codex, Cursor și alții):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### Ce citește și ce păstrează

- `account-me` o singură dată: se păstrează doar numele afișat, numele de utilizator (handle) și linkul avatarului.
- `library-list`: id, dată, titlu, vizibilitate, dacă ai apreciat-o, redări, aprecieri, comentarii, durată, model, tip, stil și linkul copertei fiecărei melodii.
- Doar instrumente de citire. Nu se creează, nu se apreciază, nu se publică și nu se modifică nimic, și nu se trimite nimic nicăieri.
- Exportul nu conține versuri: pagina de rezumat omite scenele cu versuri. Extensia de browser Backup Manager for Suno exportă și versurile.

### Fișiere

- `skills/year-in-sound/SKILL.md`: pașii pentru agent (24 de segmente de câte o jumătate de lună, citite în paralel).
- `skills/year-in-sound/export.py`: construiește fișierul; doar biblioteca standard Python 3.
- `dist/year-in-sound.zip`: același folder, împachetat pentru încărcare în Claude.
- `tests/skill_export_check.py`: rulează `export.py` pe o bibliotecă simulată (melodii inventate).
