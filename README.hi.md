<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · **हिन्दी** · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

UseSuno की [Agent Skills](https://agentskills.io)। `skills/` के अंदर हर फ़ोल्डर एक skill है।

| Skill | क्या करती है |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | Suno कनेक्टर के ज़रिए आपके 2026 के Suno गानों को उस फ़ाइल में एक्सपोर्ट करती है जिसे Year in Sound सालाना रीकैप पेज खोलता है। |

कोडिंग एजेंट (Claude Code, Codex, Cursor आदि) में एक skill इंस्टॉल करने के लिए
`npx skills add UseSuno/skills --skill <name>` चलाएँ, या सभी के लिए `npx skills add UseSuno/skills`।
Claude (claude.ai, डेस्कटॉप) के लिए हर skill [`dist/`](dist) में zip के रूप में भी मौजूद है।

## year-in-sound

Suno कनेक्टर (Suno MCP) के ज़रिए आपके 2026 के Suno गानों को `suno-2026-export.json` में एक्सपोर्ट करती है:
यही वह फ़ाइल है जिसे **Year in Sound** रीकैप पेज खोलता है। आपका AI एजेंट सिर्फ़ कनेक्टर को कॉल करता है;
`export.py` नतीजों को जोड़ती है, डुप्लिकेट हटाती है, सिर्फ़ 2026 रखती है और जाँचती है कि कुछ छूटा नहीं।

फ़ाइल आपके पास ही रहती है। रीकैप पेज उसे आपके ब्राउज़र में पढ़ता है और कभी अपलोड नहीं करता।

### आपको क्या चाहिए

- ऐसा AI एजेंट जो कोड चला सके (Claude, Claude Code, Codex, Cursor आदि)।
- Suno का आधिकारिक कनेक्टर (Suno MCP), `https://api.suno.com/mcp`। यह बीटा में है: आपके Suno खाते को इसके लिए मंज़ूरी मिली होनी चाहिए।
  न API key चाहिए, न कोई और डाउनलोड। थर्ड-पार्टी "Suno MCP" सर्वर इस्तेमाल न करें।

### Suno कनेक्ट करें

- **Claude** (claude.ai, डेस्कटॉप): Customize › Connectors › + › Add custom connector। इसका नाम `Suno` रखें,
  `https://api.suno.com/mcp` डालें, कनेक्ट करें, Suno में साइन इन करें और अनुमति दें। फिर नई चैट शुरू करें।
- **Claude Code**: `claude mcp add --transport http suno https://api.suno.com/mcp` चलाएँ, फिर साइन इन करने के लिए सेशन में `/mcp` लिखें।
- **दूसरे एजेंट**: उनकी सेटिंग्स में इसी पते के साथ एक HTTP MCP सर्वर जोड़ें।

अगर आप यह कदम छोड़ देते हैं, तो skill पहले कनेक्टर जाँचती है: जो एजेंट MCP सर्वर जोड़ सकता है, वह इसे जोड़कर आपसे
साइन इन करने को कहता है; बाकी एजेंट बताते हैं कि इसे कैसे कनेक्ट करें और रुक जाते हैं।

Suno की गाइड देखें: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### इस्तेमाल कैसे करें

**बस कहिए (इंस्टॉल की ज़रूरत नहीं)।** अपने एजेंट को यह भेजें:

> Suno कनेक्टर से Year in Sound के लिए मेरा Suno 2026 एक्सपोर्ट करें।
> 1. https://github.com/UseSuno/skills/tree/main/skills/year-in-sound पर मौजूद skill फ़ोल्डर (SKILL.md और export.py) डाउनलोड करें और उसकी SKILL.md में दिए गए चरणों का पालन करें।
> 2. अगर आप अभी तक Suno कनेक्टर (Suno MCP, https://api.suno.com/mcp) से कनेक्ट नहीं हैं, तो SKILL.md के चरण 0 से शुरू करें: हो सके तो इसे खुद जोड़ें और मुझसे साइन इन करके अनुमति देने को कहें; नहीं तो मुझे बताएँ कि इसे कैसे कनेक्ट करूँ और रुक जाएँ।
> 3. काम पूरा होने पर मुझे suno-2026-export.json फ़ाइल दे दें।

**Claude में इंस्टॉल करें** (claude.ai, डेस्कटॉप): सेटिंग्स में कोड एक्ज़ीक्यूशन चालू करें,
[`dist/year-in-sound.zip`](dist/year-in-sound.zip) डाउनलोड करें, फिर साइडबार में Plugins › Add › Upload plugin चुनें
(पुराने लेआउट में: Customize › Skills)। नई चैट में कहें: "year-in-sound skill से मेरा Suno 2026 एक्सपोर्ट करें।"

**कोडिंग एजेंट में इंस्टॉल करें** (Claude Code, Codex, Cursor आदि):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### यह क्या पढ़ती है और क्या रखती है

- `account-me` एक बार: सिर्फ़ आपका डिस्प्ले नेम, हैंडल और अवतार लिंक रखा जाता है।
- `library-list`: हर गाने की id, तारीख, टाइटल, विज़िबिलिटी, आपने लाइक किया या नहीं, प्ले, लाइक, कमेंट, अवधि, मॉडल, टाइप, स्टाइल और कवर लिंक।
- सिर्फ़ पढ़ने वाले टूल। न कुछ बनाया जाता है, न लाइक, पब्लिश या बदला जाता है, और न ही कुछ कहीं भेजा जाता है।
- एक्सपोर्ट में लिरिक्स नहीं होते: रीकैप पेज लिरिक्स वाले सीन छोड़ देता है। Backup Manager for Suno ब्राउज़र एक्सटेंशन लिरिक्स भी एक्सपोर्ट करता है।

### फ़ाइलें

- `skills/year-in-sound/SKILL.md`: एजेंट के लिए चरण (आधे-आधे महीने के 24 हिस्से, एक साथ पढ़े जाते हैं)।
- `skills/year-in-sound/export.py`: फ़ाइल बनाती है; सिर्फ़ Python 3 की स्टैंडर्ड लाइब्रेरी।
- `dist/year-in-sound.zip`: वही फ़ोल्डर, Claude पर अपलोड करने के लिए पैक किया हुआ।
- `tests/skill_export_check.py`: एक नकली लाइब्रेरी (गढ़े हुए गाने) पर `export.py` चलाती है।
