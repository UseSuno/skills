<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · **Português (Brasil)** · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

[Agent Skills](https://agentskills.io) da UseSuno. Cada pasta em `skills/` é uma skill.

| Skill | O que faz |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | Exporta suas músicas do Suno de 2026, pelo conector do Suno, para o arquivo que a página de retrospectiva Year in Sound abre. |

Instale uma skill em um agente de programação (Claude Code, Codex, Cursor e outros) com
`npx skills add UseSuno/skills --skill <name>`, ou todas com `npx skills add UseSuno/skills`.
Para o Claude (claude.ai, desktop), cada skill também está empacotada em um zip em [`dist/`](dist).

## year-in-sound

Exporta suas músicas do Suno de 2026, pelo conector do Suno (Suno MCP), para `suno-2026-export.json`:
o arquivo que a página de retrospectiva **Year in Sound** abre. Seu agente de IA só chama o conector;
o `export.py` junta os resultados, remove duplicatas, mantém só 2026 e confere se nada ficou de fora.

O arquivo fica com você. A página de retrospectiva lê o arquivo no seu navegador e nunca faz upload dele.

### O que você precisa

- Um agente de IA que consiga executar código (Claude, Claude Code, Codex, Cursor e outros).
- O conector oficial do Suno (Suno MCP), `https://api.suno.com/mcp`. Ele está em beta: sua conta do Suno precisa ter sido aprovada para usá-lo.
  Não precisa de chave de API nem de nenhum outro download. Não use servidores "Suno MCP" de terceiros.

### Conecte o Suno

- **Claude** (claude.ai, desktop): Customize › Connectors › + › Add custom connector. Dê o nome `Suno`,
  informe `https://api.suno.com/mcp`, conecte, entre na sua conta do Suno e autorize. Comece um novo chat.
- **Claude Code**: rode `claude mcp add --transport http suno https://api.suno.com/mcp` e depois `/mcp` em uma sessão para entrar.
- **Outros agentes**: adicione um servidor MCP HTTP com o mesmo endereço nas configurações deles.

Se você pular esta etapa, a skill verifica o conector primeiro: um agente que consegue adicionar servidores MCP adiciona o conector e pede para você
entrar na conta; qualquer outro agente explica como conectar e para.

Veja o guia do Suno: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### Como usar

**É só pedir (sem instalar).** Envie ao seu agente:

> Exporte meu Suno 2026 para o Year in Sound com o conector do Suno.
> 1. Baixe a pasta da skill em https://github.com/UseSuno/skills/tree/main/skills/year-in-sound (SKILL.md e export.py) e siga os passos do SKILL.md dela.
> 2. Se você ainda não estiver conectado ao conector do Suno (Suno MCP, https://api.suno.com/mcp), comece pela etapa 0 do SKILL.md: adicione você mesmo se puder e me peça para entrar na conta e autorizar; caso contrário, me diga como conectar e pare.
> 3. Quando terminar, me entregue o arquivo suno-2026-export.json.

**Instale no Claude** (claude.ai, desktop): ative a execução de código nas configurações, baixe
[`dist/year-in-sound.zip`](dist/year-in-sound.zip) e, na barra lateral, escolha Plugins › Add › Upload plugin
(layout antigo: Customize › Skills). Em um novo chat, diga "Use a skill year-in-sound para exportar meu Suno 2026."

**Instale em um agente de programação** (Claude Code, Codex, Cursor e outros):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### O que é lido e guardado

- `account-me` uma vez: só seu nome de exibição, seu nome de usuário (handle) e o link do avatar são guardados.
- `library-list`: id, data, título, visibilidade, se você curtiu, reproduções, curtidas, comentários, duração, modelo, tipo, estilo e link da capa de cada música.
- Só ferramentas de leitura. Nada é criado, curtido, publicado ou alterado, e nada é enviado para lugar nenhum.
- A exportação não tem letras: a página de retrospectiva deixa de fora as cenas de letras. A extensão de navegador Backup Manager for Suno também exporta as letras.

### Arquivos

- `skills/year-in-sound/SKILL.md`: os passos para o agente (24 trechos de meio mês lidos em paralelo).
- `skills/year-in-sound/export.py`: gera o arquivo; usa só a biblioteca padrão do Python 3.
- `dist/year-in-sound.zip`: a mesma pasta, compactada para enviar ao Claude.
- `tests/skill_export_check.py`: roda o `export.py` com uma biblioteca simulada (músicas inventadas).
