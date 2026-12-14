<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · **עברית** · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

[Agent Skills](https://agentskills.io) של UseSuno. כל תיקייה תחת `skills/` היא מיומנות אחת.

| מיומנות | מה היא עושה |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | מייצאת את שירי ה-Suno שלכם מ-2026, דרך המחבר של Suno, לקובץ שדף הסיכום השנתי Year in Sound פותח. |

כדי להתקין מיומנות אחת בסוכן תכנות (Claude Code, Codex, Cursor ואחרים) הריצו
`npx skills add UseSuno/skills --skill <name>`, או את כולן עם `npx skills add UseSuno/skills`.
ל-Claude (claude.ai, אפליקציית מחשב) כל מיומנות ארוזה גם כקובץ zip בתיקייה [`dist/`](dist).

## year-in-sound

מייצאת את שירי ה-Suno שלכם מ-2026, דרך המחבר של Suno (Suno MCP), אל `suno-2026-export.json`:
הקובץ שדף הסיכום **Year in Sound** פותח. סוכן ה-AI שלכם רק קורא למחבר;
`export.py` ממזג את התוצאות, מסיר כפילויות, משאיר רק את 2026 ובודק ששום דבר לא דולג.

הקובץ נשאר אצלכם. דף הסיכום קורא אותו בדפדפן שלכם ולעולם לא מעלה אותו.

### מה צריך

- סוכן AI שיכול להריץ קוד (Claude, Claude Code, Codex, Cursor ואחרים).
- המחבר הרשמי של Suno (Suno MCP), `https://api.suno.com/mcp`. הוא בגרסת בטא: חשבון ה-Suno שלכם צריך לקבל אישור לשימוש בו.
  לא צריך מפתח API ולא שום הורדה אחרת. אל תשתמשו בשרתי "Suno MCP" של צד שלישי.

### חיבור Suno

- **Claude** (claude.ai, אפליקציית מחשב): Customize › Connectors › + › Add custom connector. תנו לו את השם `Suno`,
  הזינו `https://api.suno.com/mcp`, חברו אותו, היכנסו ל-Suno ואשרו. פתחו שיחה חדשה.
- **Claude Code**: הריצו `claude mcp add --transport http suno https://api.suno.com/mcp`, ואז `/mcp` בתוך סשן כדי להתחבר.
- **סוכנים אחרים**: הוסיפו בהגדרות שלהם שרת HTTP MCP עם אותה כתובת.

אם תדלגו על זה, המיומנות בודקת קודם את המחבר: סוכן שיכול להוסיף שרתי MCP מוסיף אותו ומבקש מכם
להתחבר; כל סוכן אחר מסביר לכם איך לחבר אותו ועוצר.

ראו את המדריך של Suno: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### שימוש

**פשוט לבקש (בלי התקנה).** שלחו לסוכן שלכם:

> ייצא את ה-Suno 2026 שלי עבור Year in Sound בעזרת המחבר של Suno.
> 1. הורד את תיקיית המיומנות מהכתובת https://github.com/UseSuno/skills/tree/main/skills/year-in-sound (SKILL.md ו-export.py) ופעל לפי השלבים בקובץ SKILL.md שבה.
> 2. אם עדיין אינך מחובר למחבר של Suno (Suno MCP, https://api.suno.com/mcp), התחל בשלב 0 של SKILL.md: אם אתה יכול, הוסף אותו בעצמך ובקש ממני להתחבר ולאשר; אחרת, הסבר לי איך לחבר אותו ועצור.
> 3. בסיום, תן לי את הקובץ suno-2026-export.json.

**התקנה ב-Claude** (claude.ai, אפליקציית מחשב): הפעילו הרצת קוד בהגדרות, הורידו את
[`dist/year-in-sound.zip`](dist/year-in-sound.zip), ואז בסרגל הצד בחרו Plugins › Add › Upload plugin
(בפריסה הישנה: Customize › Skills). בשיחה חדשה כתבו "השתמש במיומנות year-in-sound כדי לייצא את ה-Suno 2026 שלי."

**התקנה בסוכן תכנות** (Claude Code, Codex, Cursor ואחרים):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### מה נקרא ומה נשמר

- `account-me` פעם אחת: נשמרים רק שם התצוגה, שם המשתמש (handle) והקישור לתמונת הפרופיל שלכם.
- `library-list`: מזהה, תאריך, כותרת, נראות, האם סימנתם לייק, השמעות, לייקים, תגובות, משך, מודל, סוג, סגנון וקישור לעטיפה של כל שיר.
- רק כלים לקריאה בלבד. שום דבר לא נוצר, לא מקבל לייק, לא מתפרסם ולא משתנה, ושום דבר לא נשלח לשום מקום.
- הייצוא לא כולל מילות שירים: דף הסיכום משמיט את סצנות המילים. תוסף הדפדפן Backup Manager for Suno מייצא גם מילים.

### קבצים

- `skills/year-in-sound/SKILL.md`: השלבים לסוכן (24 מקטעים של חצי חודש שנקראים במקביל).
- `skills/year-in-sound/export.py`: בונה את הקובץ; רק הספרייה הסטנדרטית של Python 3.
- `dist/year-in-sound.zip`: אותה תיקייה, ארוזה להעלאה ל-Claude.
- `tests/skill_export_check.py`: מריץ את `export.py` על ספרייה מדומה (שירים מומצאים).
