<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Español** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

[Agent Skills](https://agentskills.io) de UseSuno. Cada carpeta dentro de `skills/` es una skill.

| Skill | Qué hace |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | Exporta tus canciones de Suno de 2026, mediante el conector de Suno, al archivo que abre la página de resumen Year in Sound. |

Instala una skill en un agente de programación (Claude Code, Codex, Cursor y otros) con
`npx skills add UseSuno/skills --skill <name>`, o todas con `npx skills add UseSuno/skills`.
Para Claude (claude.ai, escritorio), cada skill también está empaquetada en un zip en [`dist/`](dist).

## year-in-sound

Exporta tus canciones de Suno de 2026, mediante el conector de Suno (Suno MCP), a `suno-2026-export.json`:
el archivo que abre la página de resumen **Year in Sound**. Tu agente de IA solo llama al conector;
`export.py` combina los resultados, elimina duplicados, se queda con 2026 y comprueba que no se haya saltado nada.

El archivo se queda contigo. La página de resumen lo lee en tu navegador y nunca lo sube.

### Qué necesitas

- Un agente de IA que pueda ejecutar código (Claude, Claude Code, Codex, Cursor y otros).
- El conector oficial de Suno (Suno MCP), `https://api.suno.com/mcp`. Está en beta: tu cuenta de Suno debe estar aprobada para usarlo.
  No necesitas clave de API ni descargar nada más. No uses servidores "Suno MCP" de terceros.

### Conecta Suno

- **Claude** (claude.ai, escritorio): Customize › Connectors › + › Add custom connector. Ponle de nombre `Suno`,
  introduce `https://api.suno.com/mcp`, conecta, inicia sesión en Suno y aprueba. Empieza un chat nuevo.
- **Claude Code**: ejecuta `claude mcp add --transport http suno https://api.suno.com/mcp` y luego `/mcp` en una sesión para iniciar sesión.
- **Otros agentes**: añade un servidor MCP HTTP con la misma dirección en su configuración.

Si te saltas este paso, la skill comprueba primero el conector: un agente que puede añadir servidores MCP lo añade y te pide
que inicies sesión; cualquier otro agente te explica cómo conectarlo y se detiene.

Consulta la guía de Suno: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### Cómo usarla

**Solo pídelo (sin instalar).** Envía esto a tu agente:

> Exporta mi Suno 2026 para Year in Sound con el conector de Suno.
> 1. Descarga la carpeta de la skill en https://github.com/UseSuno/skills/tree/main/skills/year-in-sound (SKILL.md y export.py) y sigue los pasos de su SKILL.md.
> 2. Si todavía no estás conectado al conector de Suno (Suno MCP, https://api.suno.com/mcp), empieza por el paso 0 de SKILL.md: añádelo tú mismo si puedes y pídeme que inicie sesión y lo apruebe; si no, dime cómo conectarlo y detente.
> 3. Cuando termines, dame el archivo suno-2026-export.json.

**Instálala en Claude** (claude.ai, escritorio): activa la ejecución de código en la configuración, descarga
[`dist/year-in-sound.zip`](dist/year-in-sound.zip) y luego, en la barra lateral, elige Plugins › Add › Upload plugin
(diseño anterior: Customize › Skills). En un chat nuevo di "Usa la skill year-in-sound para exportar mi Suno 2026."

**Instálala en un agente de programación** (Claude Code, Codex, Cursor y otros):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### Qué lee y qué guarda

- `account-me` una vez: solo se guardan tu nombre visible, tu usuario (handle) y el enlace de tu avatar.
- `library-list`: id, fecha, título, visibilidad, si le diste me gusta, reproducciones, me gusta, comentarios, duración, modelo, tipo, estilo y enlace de la portada de cada canción.
- Solo herramientas de lectura. No se crea, se marca con me gusta, se publica ni se cambia nada, y no se envía nada a ningún sitio.
- La exportación no incluye letras: la página de resumen omite sus escenas de letras. La extensión de navegador Backup Manager for Suno también exporta las letras.

### Archivos

- `skills/year-in-sound/SKILL.md`: los pasos para el agente (24 tramos de medio mes leídos en paralelo).
- `skills/year-in-sound/export.py`: genera el archivo; solo usa la biblioteca estándar de Python 3.
- `dist/year-in-sound.zip`: la misma carpeta, empaquetada para subirla a Claude.
- `tests/skill_export_check.py`: ejecuta `export.py` con una biblioteca simulada (canciones inventadas).
