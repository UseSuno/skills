# UseSuno skills

[Agent Skills](https://agentskills.io) from UseSuno. Each folder under `skills/` is one skill.

| Skill | What it does |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | Exports your 2026 Suno songs, through the Suno connector, into the file the Year in Sound recap page opens. |

Install one skill in a coding agent (Claude Code, Codex, Cursor and others) with
`npx skills add UseSuno/skills --skill <name>`, or all of them with `npx skills add UseSuno/skills`.
For Claude (claude.ai, desktop), each skill is also packed as a zip in [`dist/`](dist).

## year-in-sound

Exports your 2026 Suno songs, through the Suno connector (Suno MCP), into `suno-2026-export.json`:
the file the **Year in Sound** recap page opens. Your AI agent only calls the connector;
`export.py` merges the results, removes duplicates, keeps 2026, and checks that nothing was skipped.

The file stays with you. The recap page reads it in your browser and never uploads it.

### Use it

You need an AI agent that is connected to Suno (the Suno connector) and can run code.

**Just ask (no install).** Send your agent:

> Export my Suno 2026 for Year in Sound with the Suno connector: download the skill folder at
> https://github.com/UseSuno/skills/tree/main/skills/year-in-sound (SKILL.md and export.py)
> and follow the steps in its SKILL.md.

**Install it in Claude** (claude.ai, desktop): turn on code execution in Settings, download
[`dist/year-in-sound.zip`](dist/year-in-sound.zip), then in the sidebar choose Plugins › Add › Upload plugin
(older layout: Customize › Skills). In a new chat say "Use the year-in-sound skill to export my Suno 2026."

**Install it in a coding agent** (Claude Code, Codex, Cursor and others):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### What it reads and keeps

- `account-me` once: only your display name, handle and avatar link are kept.
- `library-list`: id, date, title, visibility, liked, plays, likes, comments, duration, model, type, style and cover link of each song.
- Read-only tools only. Nothing is created, liked, published or changed, and nothing is sent anywhere.

### Files

- `skills/year-in-sound/SKILL.md`: the steps for the agent (24 half-month segments read in parallel).
- `skills/year-in-sound/export.py`: builds the file; Python 3 standard library only.
- `dist/year-in-sound.zip`: the same folder, packed for uploading to Claude.
- `tests/skill_export_check.py`: runs `export.py` against a simulated library (made-up songs).

---

# UseSuno skills（中文）

UseSuno 的 [Agent Skills](https://agentskills.io)。`skills/` 下面每个文件夹是一个 skill。

| Skill | 做什么 |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | 通过 Suno 连接器把你 2026 年的 Suno 歌曲导出成 Year in Sound 年度回顾网页要打开的文件。 |

在编程助手（Claude Code、Codex、Cursor 等）里装其中一个：`npx skills add UseSuno/skills --skill <名字>`；全部装上：`npx skills add UseSuno/skills`。
给 Claude（网页版、桌面版）用的 zip 在 [`dist/`](dist) 里，每个 skill 一个。

## year-in-sound

通过 Suno 连接器（Suno MCP）把你 2026 年的 Suno 歌曲导出成 `suno-2026-export.json`，也就是 **Year in Sound** 年度回顾网页要打开的文件。AI 助手只负责调用连接器，`export.py` 负责合并、去重、只留 2026 年，并检查有没有漏读。

文件留在你自己手里。年度回顾网页只在你的浏览器里读取它，不会上传。

### 怎么用

需要一个连了 Suno 连接器、能运行代码的 AI 助手。

**直接说（不用安装）。** 把这段话发给它：

> 用 Suno 连接器导出我的 Suno 2026，给 Year in Sound 用：下载
> https://github.com/UseSuno/skills/tree/main/skills/year-in-sound 这个文件夹（SKILL.md 和 export.py），按 SKILL.md 的步骤做。

**装进 Claude**（网页版、桌面版）：先在设置里打开代码执行，下载 [`dist/year-in-sound.zip`](dist/year-in-sound.zip)，在侧栏选 Plugins › Add › Upload plugin（旧版界面在 Customize › Skills）。然后新开对话说“用 year-in-sound skill 导出我的 Suno 2026”。

**装进编程助手**（Claude Code、Codex、Cursor 等）：

```
npx skills add UseSuno/skills --skill year-in-sound
```

### 读什么、存什么

- `account-me` 调一次：只保留显示名、用户名和头像链接。
- `library-list`：每首歌的 id、日期、标题、公开与否、是否喜欢、播放数、点赞数、评论数、时长、模型、类型、风格和封面链接。
- 只用读取类的工具，不生成、不点赞、不公开、不修改任何东西，也不往任何地方发送数据。

### 文件

- `skills/year-in-sound/SKILL.md`：给 AI 助手的步骤（按半个月分 24 段，同时读）。
- `skills/year-in-sound/export.py`：生成文件，只用 Python 3 标准库。
- `dist/year-in-sound.zip`：同一个文件夹打包好，上传到 Claude 用。
- `tests/skill_export_check.py`：用一个模拟的歌曲库（编造的歌）跑一遍 `export.py`。
