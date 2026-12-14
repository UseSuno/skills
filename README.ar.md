<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · **العربية** · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

[Agent Skills](https://agentskills.io) من UseSuno. كل مجلد داخل `skills/` هو مهارة واحدة.

| المهارة | ماذا تفعل |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | تصدّر أغانيك على Suno لعام 2026، عبر موصّل Suno، إلى الملف الذي تفتحه صفحة الحصاد السنوي Year in Sound. |

ثبّت مهارة واحدة في وكيل برمجة (Claude Code و Codex و Cursor وغيرها) باستخدام
`npx skills add UseSuno/skills --skill <name>`، أو ثبّتها كلها باستخدام `npx skills add UseSuno/skills`.
ولاستخدامها في Claude (موقع claude.ai وتطبيق سطح المكتب)، كل مهارة متوفرة أيضًا كملف zip في [`dist/`](dist).

## year-in-sound

تصدّر أغانيك على Suno لعام 2026، عبر موصّل Suno (Suno MCP)، إلى `suno-2026-export.json`:
وهو الملف الذي تفتحه صفحة الحصاد السنوي **Year in Sound**. وكيل الذكاء الاصطناعي لديك يستدعي الموصّل فقط؛
أما `export.py` فيدمج النتائج ويزيل التكرارات ويُبقي عام 2026 فقط ويتحقق من عدم تخطي أي شيء.

الملف يبقى معك. صفحة الحصاد تقرؤه داخل متصفحك ولا ترفعه أبدًا.

### ما تحتاجه

- وكيل ذكاء اصطناعي يستطيع تشغيل الأكواد (Claude و Claude Code و Codex و Cursor وغيرها).
- موصّل Suno الرسمي (Suno MCP)، `https://api.suno.com/mcp`. إنه في المرحلة التجريبية (Beta): يجب أن يكون حسابك على Suno معتمدًا لاستخدامه.
  لا حاجة إلى مفتاح API ولا إلى أي تنزيل آخر. لا تستخدم خوادم "Suno MCP" من جهات خارجية.

### اربط Suno

- **Claude** (موقع claude.ai وتطبيق سطح المكتب): Customize › Connectors › + › Add custom connector. سمِّه `Suno`،
  وأدخل `https://api.suno.com/mcp`، ثم اتصل وسجّل الدخول إلى Suno ووافق. بعدها ابدأ محادثة جديدة.
- **Claude Code**: شغّل `claude mcp add --transport http suno https://api.suno.com/mcp`، ثم اكتب `/mcp` في جلسة لتسجيل الدخول.
- **الوكلاء الآخرون**: أضف في إعداداتهم خادم HTTP MCP بالعنوان نفسه.

إذا تخطيت هذه الخطوة، تتحقق المهارة من الموصّل أولًا: الوكيل القادر على إضافة خوادم MCP يضيفه ويطلب منك
تسجيل الدخول؛ وأي وكيل آخر يشرح لك كيفية ربطه ثم يتوقف.

راجع دليل Suno: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### طريقة الاستخدام

**اطلب فقط (بدون تثبيت).** أرسل إلى وكيلك:

> صدّر بيانات Suno 2026 الخاصة بي لـ Year in Sound باستخدام موصّل Suno.
> 1. نزّل مجلد المهارة من https://github.com/UseSuno/skills/tree/main/skills/year-in-sound (SKILL.md و export.py) واتبع الخطوات الموجودة في ملف SKILL.md الخاص به.
> 2. إذا لم تكن متصلًا بموصّل Suno (Suno MCP، https://api.suno.com/mcp) بعد، فابدأ بالخطوة 0 في SKILL.md: أضفه بنفسك إن استطعت واطلب مني تسجيل الدخول والموافقة؛ وإلا فأخبرني كيف أربطه وتوقف.
> 3. عند الانتهاء، أعطني ملف suno-2026-export.json.

**ثبّتها في Claude** (موقع claude.ai وتطبيق سطح المكتب): فعّل تنفيذ الأكواد من الإعدادات، ونزّل
[`dist/year-in-sound.zip`](dist/year-in-sound.zip)، ثم اختر من الشريط الجانبي Plugins › Add › Upload plugin
(في الواجهة الأقدم: Customize › Skills). وفي محادثة جديدة قل: "استخدم مهارة year-in-sound لتصدير Suno 2026 الخاص بي."

**ثبّتها في وكيل برمجة** (Claude Code و Codex و Cursor وغيرها):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### ما الذي تقرؤه وتحتفظ به

- `account-me` مرة واحدة: يُحتفظ فقط باسمك المعروض واسم المستخدم (handle) ورابط صورتك الرمزية.
- `library-list`: المعرّف والتاريخ والعنوان والظهور وهل أعجبتك وعدد التشغيلات والإعجابات والتعليقات والمدة والنموذج والنوع والأسلوب ورابط الغلاف لكل أغنية.
- أدوات قراءة فقط. لا يُنشأ أي شيء ولا يُضاف إعجاب ولا يُنشر ولا يُغيَّر شيء، ولا يُرسَل أي شيء إلى أي مكان.
- لا يتضمن التصدير كلمات الأغاني: لذلك تحذف صفحة الحصاد مشاهد الكلمات. إضافة المتصفح Backup Manager for Suno تصدّر الكلمات أيضًا.

### الملفات

- `skills/year-in-sound/SKILL.md`: خطوات الوكيل (24 فترة نصف شهرية تُقرأ بالتوازي).
- `skills/year-in-sound/export.py`: ينشئ الملف؛ يستخدم مكتبة Python 3 القياسية فقط.
- `dist/year-in-sound.zip`: المجلد نفسه، مضغوطًا للرفع إلى Claude.
- `tests/skill_export_check.py`: يشغّل `export.py` على مكتبة محاكاة (أغانٍ مختلقة).
