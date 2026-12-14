<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · **Українська** · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

[Agent Skills](https://agentskills.io) від UseSuno. Кожна папка в `skills/` — це одна навичка.

| Навичка | Що робить |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | Через конектор Suno експортує ваші пісні Suno за 2026 рік у файл, який відкриває сторінка підсумків року Year in Sound. |

Встановити одну навичку в агента для програмування (Claude Code, Codex, Cursor та інші) можна командою
`npx skills add UseSuno/skills --skill <name>`, а всі одразу — командою `npx skills add UseSuno/skills`.
Для Claude (claude.ai, застосунок для комп’ютера) кожну навичку також запаковано в zip у [`dist/`](dist).

## year-in-sound

Через конектор Suno (Suno MCP) експортує ваші пісні Suno за 2026 рік у `suno-2026-export.json` —
файл, який відкриває сторінка підсумків **Year in Sound**. ШІ-агент лише викликає конектор,
а `export.py` об’єднує результати, прибирає дублікати, залишає 2026 рік і перевіряє, що нічого не пропущено.

Файл залишається у вас. Сторінка підсумків читає його у вашому браузері й нікуди не завантажує.

### Що потрібно

- ШІ-агент, який уміє запускати код (Claude, Claude Code, Codex, Cursor та інші).
- Офіційний конектор Suno (Suno MCP), `https://api.suno.com/mcp`. Він у бета-версії: ваш обліковий запис Suno має бути для нього схвалений.
  Не потрібні ні API-ключ, ні інші завантаження. Не використовуйте сторонні сервери «Suno MCP».

### Підключіть Suno

- **Claude** (claude.ai, застосунок для комп’ютера): Customize › Connectors › + › Add custom connector. Назвіть його `Suno`,
  введіть `https://api.suno.com/mcp`, підключіть, увійдіть у Suno й надайте дозвіл. Почніть новий чат.
- **Claude Code**: виконайте `claude mcp add --transport http suno https://api.suno.com/mcp`, потім введіть `/mcp` у сеансі, щоб увійти.
- **Інші агенти**: додайте в їхніх налаштуваннях HTTP MCP-сервер з тією самою адресою.

Якщо пропустити цей крок, навичка спершу перевірить конектор: агент, який уміє додавати MCP-сервери, додасть його й попросить вас
увійти; будь-який інший агент пояснить, як його підключити, і зупиниться.

Інструкція Suno: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### Як користуватися

**Просто попросіть (без встановлення).** Надішліть агентові:

> Експортуй мій Suno 2026 для Year in Sound через конектор Suno.
> 1. Завантаж папку навички за адресою https://github.com/UseSuno/skills/tree/main/skills/year-in-sound (SKILL.md і export.py) та виконай кроки з її SKILL.md.
> 2. Якщо ти ще не підключений до конектора Suno (Suno MCP, https://api.suno.com/mcp), почни з кроку 0 у SKILL.md: якщо можеш, додай його сам і попроси мене увійти та надати дозвіл; якщо ні — поясни, як його підключити, і зупинись.
> 3. Коли закінчиш, дай мені файл suno-2026-export.json.

**Встановлення в Claude** (claude.ai, застосунок для комп’ютера): увімкніть виконання коду в налаштуваннях, завантажте
[`dist/year-in-sound.zip`](dist/year-in-sound.zip), потім на бічній панелі виберіть Plugins › Add › Upload plugin
(у старому інтерфейсі: Customize › Skills). У новому чаті напишіть: «Використай навичку year-in-sound, щоб експортувати мій Suno 2026».

**Встановлення в агента для програмування** (Claude Code, Codex, Cursor та інші):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### Що читається і зберігається

- `account-me` один раз: зберігаються лише ваше відображуване ім’я, ім’я користувача (handle) і посилання на аватар.
- `library-list`: id, дата, назва, видимість, чи вподобали ви пісню, прослуховування, вподобання, коментарі, тривалість, модель, тип, стиль і посилання на обкладинку кожної пісні.
- Лише інструменти для читання. Нічого не створюється, не вподобується, не публікується й не змінюється, і нічого нікуди не надсилається.
- В експорті немає текстів пісень: сторінка підсумків пропускає сцени з текстами. Розширення для браузера Backup Manager for Suno експортує й тексти.

### Файли

- `skills/year-in-sound/SKILL.md`: кроки для агента (24 відрізки по пів місяця, читаються паралельно).
- `skills/year-in-sound/export.py`: створює файл; лише стандартна бібліотека Python 3.
- `dist/year-in-sound.zip`: та сама папка, запакована для завантаження в Claude.
- `tests/skill_export_check.py`: запускає `export.py` на змодельованій бібліотеці (вигадані пісні).
