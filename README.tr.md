<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · **Türkçe** · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

UseSuno'dan [Agent Skills](https://agentskills.io). `skills/` altındaki her klasör bir skill'dir.

| Skill | Ne yapar |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | 2026 Suno şarkılarını Suno bağlayıcısı üzerinden Year in Sound yıl özeti sayfasının açtığı dosyaya dışa aktarır. |

Bir skill'i kodlama ajanına (Claude Code, Codex, Cursor ve diğerleri)
`npx skills add UseSuno/skills --skill <name>` ile, hepsini ise `npx skills add UseSuno/skills` ile kurabilirsin.
Claude (claude.ai, masaüstü) için her skill ayrıca [`dist/`](dist) içinde zip olarak paketlenmiştir.

## year-in-sound

2026 Suno şarkılarını Suno bağlayıcısı (Suno MCP) üzerinden `suno-2026-export.json` dosyasına dışa aktarır:
**Year in Sound** yıl özeti sayfasının açtığı dosya budur. Yapay zekâ ajanın yalnızca bağlayıcıyı çağırır;
`export.py` sonuçları birleştirir, tekrarları kaldırır, 2026'yı tutar ve hiçbir şeyin atlanmadığını kontrol eder.

Dosya sende kalır. Yıl özeti sayfası onu tarayıcında okur ve asla bir yere yüklemez.

### Neye ihtiyacın var

- Kod çalıştırabilen bir yapay zekâ ajanı (Claude, Claude Code, Codex, Cursor ve diğerleri).
- Suno'nun resmî bağlayıcısı (Suno MCP), `https://api.suno.com/mcp`. Beta aşamasındadır: Suno hesabının bunun için onaylanmış olması gerekir.
  API anahtarı ya da başka bir indirme gerekmez. Üçüncü taraf "Suno MCP" sunucularını kullanma.

### Suno'yu bağla

- **Claude** (claude.ai, masaüstü): Customize › Connectors › + › Add custom connector. Adını `Suno` koy,
  `https://api.suno.com/mcp` adresini gir, bağlan, Suno'ya giriş yap ve onayla. Yeni bir sohbet başlat.
- **Claude Code**: `claude mcp add --transport http suno https://api.suno.com/mcp` komutunu çalıştır, ardından giriş yapmak için bir oturumda `/mcp` yaz.
- **Diğer ajanlar**: ayarlarına aynı adresle bir HTTP MCP sunucusu ekle.

Bu adımı atlarsan skill önce bağlayıcıyı kontrol eder: MCP sunucusu ekleyebilen bir ajan onu ekler ve senden
giriş yapmanı ister; diğer ajanlar nasıl bağlayacağını anlatır ve durur.

Suno'nun rehberine bak: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### Kullanım

**Sadece iste (kurulum yok).** Ajanına şunu gönder:

> Suno bağlayıcısıyla Year in Sound için Suno 2026'mı dışa aktar.
> 1. https://github.com/UseSuno/skills/tree/main/skills/year-in-sound adresindeki skill klasörünü (SKILL.md ve export.py) indir ve içindeki SKILL.md'de yazan adımları izle.
> 2. Henüz Suno bağlayıcısına (Suno MCP, https://api.suno.com/mcp) bağlı değilsen SKILL.md'nin 0. adımıyla başla: yapabiliyorsan kendin ekle ve benden giriş yapıp onaylamamı iste; yapamıyorsan nasıl bağlayacağımı söyle ve dur.
> 3. Bitince suno-2026-export.json dosyasını bana ver.

**Claude'a kur** (claude.ai, masaüstü): ayarlardan kod çalıştırmayı aç,
[`dist/year-in-sound.zip`](dist/year-in-sound.zip) dosyasını indir, sonra kenar çubuğunda Plugins › Add › Upload plugin'i seç
(eski düzen: Customize › Skills). Yeni bir sohbette "Suno 2026'mı dışa aktarmak için year-in-sound skill'ini kullan." de.

**Kodlama ajanına kur** (Claude Code, Codex, Cursor ve diğerleri):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### Neyi okur, neyi saklar

- `account-me` bir kez: yalnızca görünen adın, kullanıcı adın (handle) ve avatar bağlantın saklanır.
- `library-list`: her şarkının id'si, tarihi, başlığı, görünürlüğü, beğenip beğenmediğin, dinlenme sayısı, beğeni sayısı, yorum sayısı, süresi, modeli, türü, stili ve kapak bağlantısı.
- Yalnızca okuma araçları. Hiçbir şey oluşturulmaz, beğenilmez, yayımlanmaz ya da değiştirilmez ve hiçbir şey hiçbir yere gönderilmez.
- Dışa aktarılan dosyada şarkı sözleri yoktur: yıl özeti sayfası söz sahnelerini atlar. Backup Manager for Suno tarayıcı uzantısı sözleri de dışa aktarır.

### Dosyalar

- `skills/year-in-sound/SKILL.md`: ajan için adımlar (paralel okunan 24 yarım aylık dilim).
- `skills/year-in-sound/export.py`: dosyayı oluşturur; yalnızca Python 3 standart kütüphanesi.
- `dist/year-in-sound.zip`: aynı klasörün Claude'a yüklemek için paketlenmiş hali.
- `tests/skill_export_check.py`: `export.py`'yi simüle edilmiş bir kitaplıkta (uydurma şarkılarla) çalıştırır.
