<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · **日本語** · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

UseSuno の [Agent Skills](https://agentskills.io) です。`skills/` 内の各フォルダーが 1 つのスキルです。

| スキル | 内容 |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | Suno コネクタ経由で 2026 年の Suno の曲を書き出し、Year in Sound の振り返りページで開くファイルを作ります。 |

コーディングエージェント（Claude Code、Codex、Cursor など）にスキルを 1 つ入れるには
`npx skills add UseSuno/skills --skill <name>`、すべて入れるには `npx skills add UseSuno/skills` を実行します。
Claude（claude.ai、デスクトップ版）向けには、各スキルを zip にしたものが [`dist/`](dist) にあります。

## year-in-sound

Suno コネクタ（Suno MCP）経由で 2026 年の Suno の曲を `suno-2026-export.json` に書き出します。
これは **Year in Sound** の振り返りページが開くファイルです。AI エージェントはコネクタを呼び出すだけで、
`export.py` が結果をまとめ、重複を取り除き、2026 年の曲だけを残し、読み漏れがないかを確認します。

ファイルは手元に残ります。振り返りページはブラウザー内で読み込むだけで、アップロードはしません。

### 必要なもの

- コードを実行できる AI エージェント（Claude、Claude Code、Codex、Cursor など）。
- Suno 公式のコネクタ（Suno MCP）、`https://api.suno.com/mcp`。現在ベータ版のため、Suno アカウントが利用を承認されている必要があります。
  API キーも、ほかのダウンロードも不要です。サードパーティの「Suno MCP」サーバーは使わないでください。

### Suno を接続する

- **Claude**（claude.ai、デスクトップ版）：Customize › Connectors › + › Add custom connector。名前を `Suno` にし、
  `https://api.suno.com/mcp` を入力して接続し、Suno にサインインして許可します。そのあと新しいチャットを始めます。
- **Claude Code**：`claude mcp add --transport http suno https://api.suno.com/mcp` を実行し、セッション内で `/mcp` を入力してサインインします。
- **ほかのエージェント**：設定で同じアドレスの HTTP MCP サーバーを追加します。

この手順を飛ばしても、スキルが最初にコネクタを確認します。MCP サーバーを追加できるエージェントは自分で追加してサインインを求め、
それ以外のエージェントは接続方法を案内して止まります。

Suno のガイド：[How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### 使い方

**頼むだけ（インストール不要）。** エージェントに次のように送ります：

> Suno コネクタを使って、Year in Sound 用に私の Suno 2026 を書き出してください。
> 1. https://github.com/UseSuno/skills/tree/main/skills/year-in-sound のスキルフォルダー（SKILL.md と export.py）をダウンロードし、SKILL.md の手順に従ってください。
> 2. まだ Suno コネクタ（Suno MCP、https://api.suno.com/mcp ）に接続していない場合は、SKILL.md のステップ 0 から始めてください。自分で追加できるなら追加して、私にサインインと許可を求めてください。できない場合は接続方法を教えて、そこで止まってください。
> 3. 終わったら suno-2026-export.json ファイルを渡してください。

**Claude にインストールする**（claude.ai、デスクトップ版）：設定でコード実行をオンにし、
[`dist/year-in-sound.zip`](dist/year-in-sound.zip) をダウンロードしてから、サイドバーで Plugins › Add › Upload plugin を選びます
（以前のレイアウトでは Customize › Skills）。新しいチャットで「year-in-sound スキルを使って私の Suno 2026 を書き出して」と伝えます。

**コーディングエージェントにインストールする**（Claude Code、Codex、Cursor など）：

```
npx skills add UseSuno/skills --skill year-in-sound
```

### 読み取るものと残すもの

- `account-me` を 1 回：表示名、ハンドル、アバターのリンクだけを残します。
- `library-list`：各曲の ID、日付、タイトル、公開設定、自分のいいね、再生数、いいね数、コメント数、長さ、モデル、種類、スタイル、カバー画像のリンク。
- 読み取り専用のツールだけを使います。何も作成・いいね・公開・変更せず、どこにも送信しません。
- 書き出したファイルには歌詞が含まれないため、振り返りページでは歌詞のシーンが省かれます。Backup Manager for Suno ブラウザー拡張機能なら歌詞も書き出せます。

### ファイル

- `skills/year-in-sound/SKILL.md`：エージェント向けの手順（半月ごとの 24 区間を並行して読み取ります）。
- `skills/year-in-sound/export.py`：ファイルを作成します。Python 3 の標準ライブラリだけを使います。
- `dist/year-in-sound.zip`：同じフォルダーを Claude へのアップロード用にまとめたもの。
- `tests/skill_export_check.py`：模擬ライブラリ（架空の曲）に対して `export.py` を実行します。
