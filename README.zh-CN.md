<!-- Languages -->
[English](README.md) · **简体中文** · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

UseSuno 的 [Agent Skills](https://agentskills.io)。`skills/` 下面每个文件夹是一个 skill。

| Skill | 做什么 |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | 通过 Suno 连接器把你 2026 年的 Suno 歌曲导出成 Year in Sound 年度回顾网页要打开的文件。 |

在编程助手（Claude Code、Codex、Cursor 等）里装其中一个：`npx skills add UseSuno/skills --skill <名字>`；全部装上：`npx skills add UseSuno/skills`。
给 Claude（网页版、桌面版）用的 zip 在 [`dist/`](dist) 里，每个 skill 一个。

## year-in-sound

通过 Suno 连接器（Suno MCP）把你 2026 年的 Suno 歌曲导出成 `suno-2026-export.json`，也就是 **Year in Sound** 年度回顾网页要打开的文件。AI 助手只负责调用连接器，`export.py` 负责合并、去重、只留 2026 年，并检查有没有漏读。

文件留在你自己手里。年度回顾网页只在你的浏览器里读取它，不会上传。

### 需要什么

- 一个能运行代码的 AI 助手（Claude、Claude Code、Codex、Cursor 等）。
- Suno 官方连接器（Suno MCP），地址 `https://api.suno.com/mcp`。目前是 Beta，你的 Suno 账号要先获批。
  不需要 API 密钥，也不用另外下载什么。不要用第三方的 “Suno MCP” 服务。

### 连接 Suno

- **Claude**（网页版、桌面版）：Customize › Connectors › + › Add custom connector，名称填 `Suno`，地址填 `https://api.suno.com/mcp`，连接后登录 Suno 并授权，然后新开一个对话。
- **Claude Code**：运行 `claude mcp add --transport http suno https://api.suno.com/mcp`，再在会话里输入 `/mcp` 登录。
- **其他助手**：在设置里用同一个地址添加一个 HTTP MCP 服务器。

没先连也没关系，skill 第一步会检查：能自己添加 MCP 服务器的助手会自己加上，再请你登录；其他助手会告诉你怎么连接，然后停下。

Suno 的官方说明：[How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### 怎么用

**直接说（不用安装）。** 把这段话发给 AI 助手：

> 用 Suno 连接器导出我的 Suno 2026，给 Year in Sound 年报用。
> 1. 下载 https://github.com/UseSuno/skills/tree/main/skills/year-in-sound 这个文件夹（SKILL.md 和 export.py），按 SKILL.md 的步骤做。
> 2. 如果你还没连上 Suno 连接器（Suno MCP，地址 https://api.suno.com/mcp），先按 SKILL.md 第 0 步处理：能自己添加就添加，再请我登录授权；不能的话告诉我怎么连接，然后停下等我。
> 3. 完成后把 suno-2026-export.json 交给我。

**装进 Claude**（网页版、桌面版）：先在设置里打开代码执行，下载 [`dist/year-in-sound.zip`](dist/year-in-sound.zip)，在侧栏选 Plugins › Add › Upload plugin（旧版界面在 Customize › Skills）。然后新开对话说“用 year-in-sound skill 导出我的 Suno 2026”。

**装进编程助手**（Claude Code、Codex、Cursor 等）：

```
npx skills add UseSuno/skills --skill year-in-sound
```

### 读什么、存什么

- `account-me` 调一次：只保留显示名、用户名和头像链接。
- `library-list`：每首歌的 id、日期、标题、公开与否、是否喜欢、播放数、点赞数、评论数、时长、模型、类型、风格和封面链接。
- 只用读取类的工具，不生成、不点赞、不公开、不修改任何东西，也不往任何地方发送数据。
- 导出的数据不含歌词，年报里和歌词有关的几幕不会出现。Backup Manager for Suno 浏览器扩展可以连歌词一起导出。

### 文件

- `skills/year-in-sound/SKILL.md`：给 AI 助手的步骤（按半个月分 24 段，同时读）。
- `skills/year-in-sound/export.py`：生成文件，只用 Python 3 标准库。
- `dist/year-in-sound.zip`：同一个文件夹打包好，上传到 Claude 用。
- `tests/skill_export_check.py`：用一个模拟的歌曲库（编造的歌）跑一遍 `export.py`。
