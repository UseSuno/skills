<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · **Português (Portugal)** · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

[Agent Skills](https://agentskills.io) da UseSuno. Cada pasta em `skills/` é uma skill.

| Skill | O que faz |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | Exporta as tuas músicas do Suno de 2026, através do conector do Suno, para o ficheiro que a página de resumo Year in Sound abre. |

Instala uma skill num agente de programação (Claude Code, Codex, Cursor e outros) com
`npx skills add UseSuno/skills --skill <name>`, ou todas com `npx skills add UseSuno/skills`.
Para o Claude (claude.ai, aplicação para computador), cada skill também está num ficheiro zip em [`dist/`](dist).

## year-in-sound

Exporta as tuas músicas do Suno de 2026, através do conector do Suno (Suno MCP), para `suno-2026-export.json`:
o ficheiro que a página de resumo **Year in Sound** abre. O teu agente de IA limita-se a chamar o conector;
o `export.py` junta os resultados, remove duplicados, mantém apenas 2026 e verifica que nada ficou de fora.

O ficheiro fica contigo. A página de resumo lê-o no teu navegador e nunca o carrega para lado nenhum.

### O que precisas

- Um agente de IA capaz de executar código (Claude, Claude Code, Codex, Cursor e outros).
- O conector oficial do Suno (Suno MCP), `https://api.suno.com/mcp`. Está em beta: a tua conta Suno tem de estar aprovada para o usar.
  Não é preciso chave de API nem mais nenhuma transferência. Não uses servidores "Suno MCP" de terceiros.

### Ligar o Suno

- **Claude** (claude.ai, aplicação para computador): Customize › Connectors › + › Add custom connector. Dá-lhe o nome `Suno`,
  introduz `https://api.suno.com/mcp`, liga, inicia sessão no Suno e autoriza. Começa uma nova conversa.
- **Claude Code**: executa `claude mcp add --transport http suno https://api.suno.com/mcp` e depois `/mcp` numa sessão para iniciar sessão.
- **Outros agentes**: adiciona um servidor MCP HTTP com o mesmo endereço nas definições deles.

Se saltares este passo, a skill verifica primeiro o conector: um agente que consiga adicionar servidores MCP adiciona-o e pede-te
para iniciares sessão; qualquer outro agente explica-te como o ligar e para.

Consulta o guia do Suno: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### Como usar

**Basta pedir (sem instalar).** Envia ao teu agente:

> Exporta o meu Suno 2026 para o Year in Sound com o conector do Suno.
> 1. Transfere a pasta da skill em https://github.com/UseSuno/skills/tree/main/skills/year-in-sound (SKILL.md e export.py) e segue os passos do respetivo SKILL.md.
> 2. Se ainda não estiveres ligado ao conector do Suno (Suno MCP, https://api.suno.com/mcp), começa pelo passo 0 do SKILL.md: adiciona-o tu mesmo se conseguires e pede-me para iniciar sessão e autorizar; caso contrário, diz-me como o ligar e para.
> 3. Quando terminares, dá-me o ficheiro suno-2026-export.json.

**Instalar no Claude** (claude.ai, aplicação para computador): ativa a execução de código nas definições, transfere
[`dist/year-in-sound.zip`](dist/year-in-sound.zip) e depois, na barra lateral, escolhe Plugins › Add › Upload plugin
(esquema antigo: Customize › Skills). Numa nova conversa, diz "Usa a skill year-in-sound para exportar o meu Suno 2026."

**Instalar num agente de programação** (Claude Code, Codex, Cursor e outros):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### O que lê e guarda

- `account-me` uma vez: só são guardados o teu nome visível, o teu identificador (handle) e a ligação do avatar.
- `library-list`: id, data, título, visibilidade, se gostaste, reproduções, gostos, comentários, duração, modelo, tipo, estilo e ligação da capa de cada música.
- Apenas ferramentas de leitura. Nada é criado, marcado com gosto, publicado ou alterado, e nada é enviado para lado nenhum.
- A exportação não inclui letras: a página de resumo omite as cenas das letras. A extensão de navegador Backup Manager for Suno também exporta as letras.

### Ficheiros

- `skills/year-in-sound/SKILL.md`: os passos para o agente (24 segmentos de meio mês lidos em paralelo).
- `skills/year-in-sound/export.py`: cria o ficheiro; usa apenas a biblioteca padrão do Python 3.
- `dist/year-in-sound.zip`: a mesma pasta, compactada para carregar no Claude.
- `tests/skill_export_check.py`: executa o `export.py` com uma biblioteca simulada (músicas inventadas).
