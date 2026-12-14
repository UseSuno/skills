<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · **한국어** · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

UseSuno의 [Agent Skills](https://agentskills.io)입니다. `skills/` 아래의 폴더 하나가 스킬 하나입니다.

| 스킬 | 하는 일 |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | Suno 커넥터를 통해 2026년 Suno 노래를 Year in Sound 결산 페이지가 여는 파일로 내보냅니다. |

코딩 에이전트(Claude Code, Codex, Cursor 등)에 스킬 하나를 설치하려면
`npx skills add UseSuno/skills --skill <name>`, 전부 설치하려면 `npx skills add UseSuno/skills`를 실행하세요.
Claude(claude.ai, 데스크톱)용으로는 각 스킬을 zip으로 묶은 파일이 [`dist/`](dist)에 있습니다.

## year-in-sound

Suno 커넥터(Suno MCP)를 통해 2026년 Suno 노래를 `suno-2026-export.json`으로 내보냅니다.
**Year in Sound** 결산 페이지가 여는 파일입니다. AI 에이전트는 커넥터를 호출하기만 하고,
`export.py`가 결과를 합치고, 중복을 없애고, 2026년 것만 남긴 뒤 빠진 것이 없는지 확인합니다.

파일은 내 손에만 남습니다. 결산 페이지는 브라우저 안에서 파일을 읽을 뿐 업로드하지 않습니다.

### 필요한 것

- 코드를 실행할 수 있는 AI 에이전트(Claude, Claude Code, Codex, Cursor 등).
- Suno 공식 커넥터(Suno MCP), `https://api.suno.com/mcp`. 현재 베타라서 Suno 계정이 사용 승인을 받아야 합니다.
  API 키나 다른 다운로드는 필요 없습니다. 서드파티 "Suno MCP" 서버는 사용하지 마세요.

### Suno 연결하기

- **Claude**(claude.ai, 데스크톱): Customize › Connectors › + › Add custom connector. 이름은 `Suno`로 하고,
  `https://api.suno.com/mcp`를 입력해 연결한 뒤 Suno에 로그인해 승인하세요. 그다음 새 채팅을 시작하세요.
- **Claude Code**: `claude mcp add --transport http suno https://api.suno.com/mcp`를 실행한 뒤, 세션에서 `/mcp`를 입력해 로그인하세요.
- **다른 에이전트**: 설정에서 같은 주소로 HTTP MCP 서버를 추가하세요.

이 단계를 건너뛰어도 스킬이 먼저 커넥터를 확인합니다. MCP 서버를 추가할 수 있는 에이전트는 직접 추가한 뒤 로그인을 요청하고,
그렇지 않은 에이전트는 연결 방법을 알려 주고 멈춥니다.

Suno 안내 문서: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### 사용하기

**그냥 부탁하기(설치 없음).** 에이전트에게 이렇게 보내세요:

> Suno 커넥터로 Year in Sound용 내 Suno 2026을 내보내 줘.
> 1. https://github.com/UseSuno/skills/tree/main/skills/year-in-sound 에 있는 스킬 폴더(SKILL.md와 export.py)를 내려받고 SKILL.md의 단계를 따라 줘.
> 2. 아직 Suno 커넥터(Suno MCP, https://api.suno.com/mcp )에 연결되어 있지 않다면 SKILL.md의 0단계부터 시작해 줘. 직접 추가할 수 있으면 추가하고 나에게 로그인과 승인을 요청해 줘. 그럴 수 없으면 연결 방법을 알려 주고 멈춰 줘.
> 3. 끝나면 suno-2026-export.json 파일을 줘.

**Claude에 설치하기**(claude.ai, 데스크톱): 설정에서 코드 실행을 켜고,
[`dist/year-in-sound.zip`](dist/year-in-sound.zip)을 내려받은 다음, 사이드바에서 Plugins › Add › Upload plugin을 선택하세요
(이전 레이아웃: Customize › Skills). 새 채팅에서 "year-in-sound 스킬로 내 Suno 2026을 내보내 줘"라고 말하세요.

**코딩 에이전트에 설치하기**(Claude Code, Codex, Cursor 등):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### 읽는 것과 남기는 것

- `account-me` 한 번: 표시 이름, 핸들, 프로필 사진 링크만 남깁니다.
- `library-list`: 노래마다 ID, 날짜, 제목, 공개 여부, 내 좋아요 여부, 재생 수, 좋아요 수, 댓글 수, 길이, 모델, 유형, 스타일, 커버 링크.
- 읽기 전용 도구만 사용합니다. 아무것도 만들거나, 좋아요를 누르거나, 공개하거나, 바꾸지 않으며, 어디에도 보내지 않습니다.
- 내보낸 파일에는 가사가 없으므로 결산 페이지에서 가사 장면은 빠집니다. Backup Manager for Suno 브라우저 확장 프로그램은 가사도 함께 내보냅니다.

### 파일

- `skills/year-in-sound/SKILL.md`: 에이전트를 위한 단계(반달 단위 24개 구간을 동시에 읽음).
- `skills/year-in-sound/export.py`: 파일을 만듭니다. Python 3 표준 라이브러리만 사용합니다.
- `dist/year-in-sound.zip`: 같은 폴더를 Claude 업로드용으로 묶은 것.
- `tests/skill_export_check.py`: 가상의 라이브러리(지어낸 노래)로 `export.py`를 실행합니다.
