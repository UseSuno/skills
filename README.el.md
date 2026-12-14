<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · **Ελληνικά** · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

[Agent Skills](https://agentskills.io) από τη UseSuno. Κάθε φάκελος στο `skills/` είναι ένα skill.

| Skill | Τι κάνει |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | Εξάγει τα τραγούδια σου στο Suno για το 2026, μέσω του connector του Suno, στο αρχείο που ανοίγει η σελίδα ανασκόπησης Year in Sound. |

Εγκατάστησε ένα skill σε έναν βοηθό προγραμματισμού (Claude Code, Codex, Cursor κ.ά.) με
`npx skills add UseSuno/skills --skill <name>`, ή όλα με `npx skills add UseSuno/skills`.
Για το Claude (claude.ai, εφαρμογή υπολογιστή), κάθε skill υπάρχει επίσης ως zip στο [`dist/`](dist).

## year-in-sound

Εξάγει τα τραγούδια σου στο Suno για το 2026, μέσω του connector του Suno (Suno MCP), στο `suno-2026-export.json`:
το αρχείο που ανοίγει η σελίδα ανασκόπησης **Year in Sound**. Ο βοηθός AI απλώς καλεί τον connector·
το `export.py` συνδυάζει τα αποτελέσματα, αφαιρεί τα διπλότυπα, κρατά το 2026 και ελέγχει ότι δεν παραλείφθηκε τίποτα.

Το αρχείο μένει σε σένα. Η σελίδα ανασκόπησης το διαβάζει στο πρόγραμμα περιήγησής σου και δεν το ανεβάζει ποτέ.

### Τι χρειάζεσαι

- Έναν βοηθό AI που μπορεί να εκτελεί κώδικα (Claude, Claude Code, Codex, Cursor κ.ά.).
- Τον επίσημο connector του Suno (Suno MCP), `https://api.suno.com/mcp`. Είναι σε beta: ο λογαριασμός σου στο Suno πρέπει να έχει εγκριθεί γι' αυτόν.
  Δεν χρειάζεται κλειδί API ούτε άλλη λήψη. Μη χρησιμοποιείς διακομιστές «Suno MCP» τρίτων.

### Σύνδεση του Suno

- **Claude** (claude.ai, εφαρμογή υπολογιστή): Customize › Connectors › + › Add custom connector. Δώσε του το όνομα `Suno`,
  γράψε `https://api.suno.com/mcp`, σύνδεσέ τον, συνδέσου στο Suno και έγκρινε. Ξεκίνα νέα συνομιλία.
- **Claude Code**: εκτέλεσε `claude mcp add --transport http suno https://api.suno.com/mcp` και μετά `/mcp` σε μια συνεδρία για να συνδεθείς.
- **Άλλοι βοηθοί**: πρόσθεσε στις ρυθμίσεις τους έναν διακομιστή HTTP MCP με την ίδια διεύθυνση.

Αν το παραλείψεις, το skill ελέγχει πρώτα τον connector: ένας βοηθός που μπορεί να προσθέτει διακομιστές MCP τον προσθέτει και σου ζητά
να συνδεθείς· οποιοσδήποτε άλλος σου εξηγεί πώς να τον συνδέσεις και σταματά.

Δες τον οδηγό του Suno: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### Χρήση

**Απλώς ζήτα το (χωρίς εγκατάσταση).** Στείλε στον βοηθό σου:

> Κάνε εξαγωγή του Suno 2026 μου για το Year in Sound με τον connector του Suno.
> 1. Κατέβασε τον φάκελο του skill από το https://github.com/UseSuno/skills/tree/main/skills/year-in-sound (SKILL.md και export.py) και ακολούθησε τα βήματα του SKILL.md του.
> 2. Αν δεν είσαι ακόμη συνδεδεμένος στον connector του Suno (Suno MCP, https://api.suno.com/mcp), ξεκίνα από το βήμα 0 του SKILL.md: πρόσθεσέ τον μόνος σου αν μπορείς και ζήτα μου να συνδεθώ και να τον εγκρίνω· αλλιώς πες μου πώς να τον συνδέσω και σταμάτα.
> 3. Όταν τελειώσεις, δώσε μου το αρχείο suno-2026-export.json.

**Εγκατάσταση στο Claude** (claude.ai, εφαρμογή υπολογιστή): ενεργοποίησε την εκτέλεση κώδικα στις ρυθμίσεις, κατέβασε το
[`dist/year-in-sound.zip`](dist/year-in-sound.zip) και μετά στην πλαϊνή στήλη επίλεξε Plugins › Add › Upload plugin
(παλαιότερη διάταξη: Customize › Skills). Σε νέα συνομιλία γράψε «Χρησιμοποίησε το skill year-in-sound για να κάνεις εξαγωγή του Suno 2026 μου.»

**Εγκατάσταση σε βοηθό προγραμματισμού** (Claude Code, Codex, Cursor κ.ά.):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### Τι διαβάζει και τι κρατά

- `account-me` μία φορά: κρατιούνται μόνο το εμφανιζόμενο όνομα, το όνομα χρήστη (handle) και ο σύνδεσμος της εικόνας προφίλ σου.
- `library-list`: id, ημερομηνία, τίτλος, ορατότητα, αν σου αρέσει, αναπαραγωγές, likes, σχόλια, διάρκεια, μοντέλο, τύπος, στυλ και σύνδεσμος εξωφύλλου κάθε τραγουδιού.
- Μόνο εργαλεία ανάγνωσης. Τίποτα δεν δημιουργείται, δεν παίρνει like, δεν δημοσιεύεται ούτε αλλάζει, και τίποτα δεν στέλνεται πουθενά.
- Η εξαγωγή δεν περιέχει στίχους: η σελίδα ανασκόπησης παραλείπει τις σκηνές με στίχους. Η επέκταση προγράμματος περιήγησης Backup Manager for Suno εξάγει και στίχους.

### Αρχεία

- `skills/year-in-sound/SKILL.md`: τα βήματα για τον βοηθό (24 τμήματα μισού μήνα που διαβάζονται παράλληλα).
- `skills/year-in-sound/export.py`: δημιουργεί το αρχείο· μόνο η τυπική βιβλιοθήκη της Python 3.
- `dist/year-in-sound.zip`: ο ίδιος φάκελος, πακεταρισμένος για ανέβασμα στο Claude.
- `tests/skill_export_check.py`: εκτελεί το `export.py` σε μια προσομοιωμένη βιβλιοθήκη (φανταστικά τραγούδια).
