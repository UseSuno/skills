<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Italiano** · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

[Agent Skills](https://agentskills.io) di UseSuno. Ogni cartella in `skills/` è una skill.

| Skill | Cosa fa |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | Esporta i tuoi brani Suno del 2026, tramite il connettore Suno, nel file che apre la pagina di riepilogo Year in Sound. |

Installa una skill in un agente di programmazione (Claude Code, Codex, Cursor e altri) con
`npx skills add UseSuno/skills --skill <name>`, oppure tutte con `npx skills add UseSuno/skills`.
Per Claude (claude.ai, app desktop), ogni skill è disponibile anche come zip in [`dist/`](dist).

## year-in-sound

Esporta i tuoi brani Suno del 2026, tramite il connettore Suno (Suno MCP), in `suno-2026-export.json`:
il file che apre la pagina di riepilogo **Year in Sound**. Il tuo agente IA si limita a chiamare il connettore;
`export.py` unisce i risultati, rimuove i duplicati, tiene solo il 2026 e controlla che non sia stato saltato nulla.

Il file resta a te. La pagina di riepilogo lo legge nel tuo browser e non lo carica mai online.

### Cosa ti serve

- Un agente IA in grado di eseguire codice (Claude, Claude Code, Codex, Cursor e altri).
- Il connettore ufficiale di Suno (Suno MCP), `https://api.suno.com/mcp`. È in beta: il tuo account Suno deve essere stato approvato.
  Non servono chiavi API né altri download. Non usare server "Suno MCP" di terze parti.

### Collega Suno

- **Claude** (claude.ai, app desktop): Customize › Connectors › + › Add custom connector. Chiamalo `Suno`,
  inserisci `https://api.suno.com/mcp`, collegalo, accedi a Suno e autorizza. Apri una nuova chat.
- **Claude Code**: esegui `claude mcp add --transport http suno https://api.suno.com/mcp`, poi `/mcp` in una sessione per accedere.
- **Altri agenti**: aggiungi nelle loro impostazioni un server MCP HTTP con lo stesso indirizzo.

Se salti questo passaggio, la skill controlla prima il connettore: un agente che può aggiungere server MCP lo aggiunge e ti chiede
di accedere; qualsiasi altro agente ti spiega come collegarlo e si ferma.

Vedi la guida di Suno: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### Come usarla

**Chiedilo e basta (senza installare).** Invia al tuo agente:

> Esporta il mio Suno 2026 per Year in Sound con il connettore Suno.
> 1. Scarica la cartella della skill da https://github.com/UseSuno/skills/tree/main/skills/year-in-sound (SKILL.md ed export.py) e segui i passaggi del suo SKILL.md.
> 2. Se non sei ancora collegato al connettore Suno (Suno MCP, https://api.suno.com/mcp), parti dal passaggio 0 di SKILL.md: aggiungilo tu se puoi e chiedimi di accedere e autorizzarlo; altrimenti spiegami come collegarlo e fermati.
> 3. Quando hai finito, dammi il file suno-2026-export.json.

**Installala in Claude** (claude.ai, app desktop): attiva l'esecuzione del codice nelle impostazioni, scarica
[`dist/year-in-sound.zip`](dist/year-in-sound.zip), poi nella barra laterale scegli Plugins › Add › Upload plugin
(layout precedente: Customize › Skills). In una nuova chat scrivi "Usa la skill year-in-sound per esportare il mio Suno 2026."

**Installala in un agente di programmazione** (Claude Code, Codex, Cursor e altri):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### Cosa legge e cosa conserva

- `account-me` una volta: vengono conservati solo il nome visualizzato, l'handle e il link all'avatar.
- `library-list`: id, data, titolo, visibilità, se ti piace, ascolti, mi piace, commenti, durata, modello, tipo, stile e link della copertina di ogni brano.
- Solo strumenti di lettura. Niente viene creato, pubblicato o modificato, non si mette nessun mi piace e non viene inviato nulla da nessuna parte.
- L'esportazione non contiene i testi: la pagina di riepilogo salta le scene dedicate ai testi. L'estensione per browser Backup Manager for Suno esporta anche i testi.

### File

- `skills/year-in-sound/SKILL.md`: i passaggi per l'agente (24 segmenti di mezzo mese letti in parallelo).
- `skills/year-in-sound/export.py`: crea il file; usa solo la libreria standard di Python 3.
- `dist/year-in-sound.zip`: la stessa cartella, compressa per il caricamento su Claude.
- `tests/skill_export_check.py`: esegue `export.py` su una libreria simulata (brani inventati).
