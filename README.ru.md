<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · **Русский** · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

[Agent Skills](https://agentskills.io) от UseSuno. Каждая папка в `skills/` — это один навык.

| Навык | Что делает |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | Через коннектор Suno выгружает ваши песни Suno за 2026 год в файл, который открывает страница итогов года Year in Sound. |

Установить один навык в агента для программирования (Claude Code, Codex, Cursor и другие) можно командой
`npx skills add UseSuno/skills --skill <name>`, а все сразу — командой `npx skills add UseSuno/skills`.
Для Claude (claude.ai, приложение для компьютера) каждый навык также упакован в zip в [`dist/`](dist).

## year-in-sound

Через коннектор Suno (Suno MCP) выгружает ваши песни Suno за 2026 год в `suno-2026-export.json` —
файл, который открывает страница итогов **Year in Sound**. ИИ-агент только вызывает коннектор,
а `export.py` объединяет результаты, убирает дубликаты, оставляет 2026 год и проверяет, что ничего не пропущено.

Файл остаётся у вас. Страница итогов читает его в вашем браузере и никуда не загружает.

### Что нужно

- ИИ-агент, который умеет запускать код (Claude, Claude Code, Codex, Cursor и другие).
- Официальный коннектор Suno (Suno MCP), `https://api.suno.com/mcp`. Он в бета-версии: ваш аккаунт Suno должен быть для него одобрен.
  Ни API-ключ, ни другие загрузки не нужны. Не используйте сторонние серверы «Suno MCP».

### Подключите Suno

- **Claude** (claude.ai, приложение для компьютера): Customize › Connectors › + › Add custom connector. Назовите его `Suno`,
  введите `https://api.suno.com/mcp`, подключите, войдите в Suno и подтвердите доступ. Начните новый чат.
- **Claude Code**: выполните `claude mcp add --transport http suno https://api.suno.com/mcp`, затем введите `/mcp` в сеансе, чтобы войти.
- **Другие агенты**: добавьте в их настройках HTTP MCP-сервер с тем же адресом.

Если пропустить этот шаг, навык сначала проверит коннектор: агент, который умеет добавлять MCP-серверы, добавит его и попросит вас
войти; любой другой агент объяснит, как его подключить, и остановится.

Инструкция Suno: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### Как пользоваться

**Просто попросите (без установки).** Отправьте агенту:

> Выгрузи мой Suno 2026 для Year in Sound через коннектор Suno.
> 1. Скачай папку навыка по адресу https://github.com/UseSuno/skills/tree/main/skills/year-in-sound (SKILL.md и export.py) и выполни шаги из её SKILL.md.
> 2. Если ты ещё не подключён к коннектору Suno (Suno MCP, https://api.suno.com/mcp), начни с шага 0 в SKILL.md: если можешь, добавь его сам и попроси меня войти и подтвердить доступ; если нет — объясни, как его подключить, и остановись.
> 3. Когда закончишь, отдай мне файл suno-2026-export.json.

**Установка в Claude** (claude.ai, приложение для компьютера): включите выполнение кода в настройках, скачайте
[`dist/year-in-sound.zip`](dist/year-in-sound.zip), затем на боковой панели выберите Plugins › Add › Upload plugin
(в старом интерфейсе: Customize › Skills). В новом чате напишите: «Используй навык year-in-sound, чтобы выгрузить мой Suno 2026».

**Установка в агента для программирования** (Claude Code, Codex, Cursor и другие):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### Что читается и сохраняется

- `account-me` один раз: сохраняются только ваше отображаемое имя, имя пользователя (handle) и ссылка на аватар.
- `library-list`: id, дата, название, видимость, ваш лайк, прослушивания, лайки, комментарии, длительность, модель, тип, стиль и ссылка на обложку каждой песни.
- Только инструменты для чтения. Ничего не создаётся, не лайкается, не публикуется и не меняется, и ничего никуда не отправляется.
- В выгрузке нет текстов песен: страница итогов пропускает сцены с текстами. Браузерное расширение Backup Manager for Suno выгружает и тексты.

### Файлы

- `skills/year-in-sound/SKILL.md`: шаги для агента (24 отрезка по полмесяца, читаются параллельно).
- `skills/year-in-sound/export.py`: собирает файл; только стандартная библиотека Python 3.
- `dist/year-in-sound.zip`: та же папка, упакованная для загрузки в Claude.
- `tests/skill_export_check.py`: запускает `export.py` на смоделированной библиотеке (выдуманные песни).
