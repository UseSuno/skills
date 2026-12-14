<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · **Polski** · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

[Agent Skills](https://agentskills.io) od UseSuno. Każdy folder w `skills/` to jeden skill.

| Skill | Co robi |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | Eksportuje Twoje utwory z Suno z 2026 roku, przez konektor Suno, do pliku, który otwiera strona podsumowania Year in Sound. |

Zainstaluj jeden skill w agencie do programowania (Claude Code, Codex, Cursor i inne) poleceniem
`npx skills add UseSuno/skills --skill <name>` albo wszystkie poleceniem `npx skills add UseSuno/skills`.
Dla Claude (claude.ai, aplikacja desktopowa) każdy skill jest też spakowany jako zip w [`dist/`](dist).

## year-in-sound

Eksportuje Twoje utwory z Suno z 2026 roku, przez konektor Suno (Suno MCP), do pliku `suno-2026-export.json`:
tego, który otwiera strona podsumowania **Year in Sound**. Twój agent AI tylko wywołuje konektor;
`export.py` scala wyniki, usuwa duplikaty, zostawia rok 2026 i sprawdza, czy nic nie zostało pominięte.

Plik zostaje u Ciebie. Strona podsumowania odczytuje go w Twojej przeglądarce i nigdy go nie wysyła.

### Czego potrzebujesz

- Agenta AI, który potrafi uruchamiać kod (Claude, Claude Code, Codex, Cursor i inne).
- Oficjalnego konektora Suno (Suno MCP), `https://api.suno.com/mcp`. Jest w wersji beta: Twoje konto Suno musi mieć na niego zgodę.
  Nie potrzebujesz klucza API ani niczego więcej do pobrania. Nie używaj zewnętrznych serwerów „Suno MCP”.

### Połącz Suno

- **Claude** (claude.ai, aplikacja desktopowa): Customize › Connectors › + › Add custom connector. Nazwij go `Suno`,
  wpisz `https://api.suno.com/mcp`, połącz, zaloguj się do Suno i zatwierdź. Rozpocznij nowy czat.
- **Claude Code**: uruchom `claude mcp add --transport http suno https://api.suno.com/mcp`, a potem `/mcp` w sesji, aby się zalogować.
- **Inni agenci**: dodaj w ich ustawieniach serwer HTTP MCP z tym samym adresem.

Jeśli pominiesz ten krok, skill najpierw sprawdzi konektor: agent, który umie dodawać serwery MCP, doda go i poprosi Cię
o zalogowanie; każdy inny agent powie Ci, jak go połączyć, i się zatrzyma.

Zobacz poradnik Suno: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### Jak używać

**Po prostu poproś (bez instalacji).** Wyślij swojemu agentowi:

> Wyeksportuj mój Suno 2026 dla Year in Sound przez konektor Suno.
> 1. Pobierz folder skilla z https://github.com/UseSuno/skills/tree/main/skills/year-in-sound (SKILL.md i export.py) i wykonaj kroki z jego SKILL.md.
> 2. Jeśli nie masz jeszcze połączenia z konektorem Suno (Suno MCP, https://api.suno.com/mcp), zacznij od kroku 0 w SKILL.md: dodaj go sam, jeśli możesz, i poproś mnie o zalogowanie się i zatwierdzenie; w przeciwnym razie powiedz mi, jak go połączyć, i zatrzymaj się.
> 3. Gdy skończysz, przekaż mi plik suno-2026-export.json.

**Zainstaluj w Claude** (claude.ai, aplikacja desktopowa): włącz wykonywanie kodu w ustawieniach, pobierz
[`dist/year-in-sound.zip`](dist/year-in-sound.zip), a potem na pasku bocznym wybierz Plugins › Add › Upload plugin
(starszy układ: Customize › Skills). W nowym czacie napisz: „Użyj skilla year-in-sound, aby wyeksportować mój Suno 2026”.

**Zainstaluj w agencie do programowania** (Claude Code, Codex, Cursor i inne):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### Co odczytuje i co zachowuje

- `account-me` jeden raz: zachowywane są tylko Twoja nazwa wyświetlana, nazwa użytkownika (handle) i link do awatara.
- `library-list`: id, data, tytuł, widoczność, Twoje polubienie, odtworzenia, polubienia, komentarze, czas trwania, model, typ, styl i link do okładki każdego utworu.
- Tylko narzędzia do odczytu. Nic nie jest tworzone, polubione, publikowane ani zmieniane i nic nie jest nigdzie wysyłane.
- Eksport nie zawiera tekstów piosenek: strona podsumowania pomija sceny z tekstami. Rozszerzenie przeglądarki Backup Manager for Suno eksportuje też teksty.

### Pliki

- `skills/year-in-sound/SKILL.md`: kroki dla agenta (24 półmiesięczne odcinki czytane równolegle).
- `skills/year-in-sound/export.py`: tworzy plik; tylko biblioteka standardowa Pythona 3.
- `dist/year-in-sound.zip`: ten sam folder, spakowany do wgrania do Claude.
- `tests/skill_export_check.py`: uruchamia `export.py` na symulowanej bibliotece (zmyślone utwory).
