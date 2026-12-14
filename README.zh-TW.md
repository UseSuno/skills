<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · **繁體中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

UseSuno 的 [Agent Skills](https://agentskills.io)。`skills/` 底下的每個資料夾就是一個 skill。

| Skill | 用途 |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | 透過 Suno 連接器，把你 2026 年的 Suno 歌曲匯出成 Year in Sound 年度回顧網頁要開啟的檔案。 |

在寫程式用的 AI 助理（Claude Code、Codex、Cursor 等）裡安裝其中一個：`npx skills add UseSuno/skills --skill <name>`；全部安裝：`npx skills add UseSuno/skills`。
給 Claude（網頁版、桌面版）使用的 zip 放在 [`dist/`](dist)，每個 skill 一個。

## year-in-sound

透過 Suno 連接器（Suno MCP），把你 2026 年的 Suno 歌曲匯出成 `suno-2026-export.json`，也就是 **Year in Sound** 年度回顧網頁要開啟的檔案。AI 助理只負責呼叫連接器，`export.py` 負責合併結果、移除重複、只保留 2026 年，並檢查有沒有漏掉。

檔案一直留在你手上。年度回顧網頁只在你的瀏覽器裡讀取，不會上傳。

### 需要什麼

- 一個能執行程式碼的 AI 助理（Claude、Claude Code、Codex、Cursor 等）。
- Suno 官方連接器（Suno MCP），網址 `https://api.suno.com/mcp`。目前還在 Beta 階段，你的 Suno 帳號必須先獲得核准。
  不需要 API 金鑰，也不用另外下載任何東西。請不要使用第三方的「Suno MCP」伺服器。

### 連接 Suno

- **Claude**（網頁版、桌面版）：Customize › Connectors › + › Add custom connector，名稱填 `Suno`，網址填 `https://api.suno.com/mcp`，連接後登入 Suno 並授權，再開一個新對話。
- **Claude Code**：執行 `claude mcp add --transport http suno https://api.suno.com/mcp`，然後在工作階段中輸入 `/mcp` 登入。
- **其他助理**：在設定裡用同一個網址新增一個 HTTP MCP 伺服器。

沒有先連接也沒關係，skill 第一步會先檢查連接器：能自行新增 MCP 伺服器的助理會自己加上，再請你登入；其他助理會告訴你怎麼連接，然後停下來。

Suno 的官方說明：[How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### 使用方式

**直接開口（免安裝）。** 把這段話傳給你的 AI 助理：

> 用 Suno 連接器匯出我的 Suno 2026，給 Year in Sound 年度回顧使用。
> 1. 下載 https://github.com/UseSuno/skills/tree/main/skills/year-in-sound 這個 skill 資料夾（SKILL.md 和 export.py），並依照 SKILL.md 的步驟進行。
> 2. 如果你還沒連上 Suno 連接器（Suno MCP，網址 https://api.suno.com/mcp），先從 SKILL.md 的第 0 步開始：能自己新增就新增，再請我登入並授權；不行的話就告訴我怎麼連接，然後停下來等我。
> 3. 完成後，把 suno-2026-export.json 檔案交給我。

**安裝到 Claude**（網頁版、桌面版）：先在設定中開啟程式碼執行，下載 [`dist/year-in-sound.zip`](dist/year-in-sound.zip)，然後在側邊欄選擇 Plugins › Add › Upload plugin（舊版介面在 Customize › Skills）。接著開一個新對話，說「用 year-in-sound skill 匯出我的 Suno 2026」。

**安裝到寫程式用的 AI 助理**（Claude Code、Codex、Cursor 等）：

```
npx skills add UseSuno/skills --skill year-in-sound
```

### 會讀取和保留什麼

- `account-me` 呼叫一次：只保留顯示名稱、帳號代稱（handle）和大頭貼連結。
- `library-list`：每首歌的 id、日期、標題、公開狀態、是否按過喜歡、播放次數、按讚數、留言數、長度、模型、類型、風格和封面連結。
- 只使用唯讀工具。不會建立、按讚、發布或修改任何東西，也不會把資料傳送到任何地方。
- 匯出的資料不含歌詞，所以年度回顧裡和歌詞有關的幾幕不會出現。Backup Manager for Suno 瀏覽器擴充功能可以連同歌詞一起匯出。

### 檔案

- `skills/year-in-sound/SKILL.md`：給 AI 助理的步驟（以半個月為單位分成 24 段，同時讀取）。
- `skills/year-in-sound/export.py`：產生檔案，只用 Python 3 標準函式庫。
- `dist/year-in-sound.zip`：同一個資料夾打包好，用來上傳到 Claude。
- `tests/skill_export_check.py`：用一個模擬的歌曲庫（虛構的歌曲）執行一次 `export.py`。
