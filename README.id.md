<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · [Tiếng Việt](README.vi.md) · **Bahasa Indonesia**

# UseSuno skills

[Agent Skills](https://agentskills.io) dari UseSuno. Setiap folder di dalam `skills/` adalah satu skill.

| Skill | Fungsinya |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | Mengekspor lagu Suno 2026 kamu, melalui konektor Suno, ke file yang dibuka halaman rekap Year in Sound. |

Pasang satu skill di agen coding (Claude Code, Codex, Cursor, dan lainnya) dengan
`npx skills add UseSuno/skills --skill <name>`, atau semuanya dengan `npx skills add UseSuno/skills`.
Untuk Claude (claude.ai, desktop), setiap skill juga tersedia dalam bentuk zip di [`dist/`](dist).

## year-in-sound

Mengekspor lagu Suno 2026 kamu, melalui konektor Suno (Suno MCP), ke `suno-2026-export.json`:
file yang dibuka halaman rekap **Year in Sound**. Agen AI kamu hanya memanggil konektor;
`export.py` menggabungkan hasilnya, menghapus duplikat, menyisakan yang 2026 saja, dan memastikan tidak ada yang terlewat.

File tetap ada di tanganmu. Halaman rekap membacanya di browser kamu dan tidak pernah mengunggahnya.

### Yang kamu perlukan

- Agen AI yang bisa menjalankan kode (Claude, Claude Code, Codex, Cursor, dan lainnya).
- Konektor resmi Suno (Suno MCP), `https://api.suno.com/mcp`. Konektor ini masih beta: akun Suno kamu harus sudah disetujui untuk menggunakannya.
  Tidak perlu kunci API dan tidak perlu mengunduh apa pun lagi. Jangan gunakan server "Suno MCP" pihak ketiga.

### Hubungkan Suno

- **Claude** (claude.ai, desktop): Customize › Connectors › + › Add custom connector. Beri nama `Suno`,
  masukkan `https://api.suno.com/mcp`, hubungkan, masuk ke Suno, lalu setujui. Mulai chat baru.
- **Claude Code**: jalankan `claude mcp add --transport http suno https://api.suno.com/mcp`, lalu ketik `/mcp` di sesi untuk masuk.
- **Agen lain**: tambahkan server HTTP MCP dengan alamat yang sama di pengaturannya.

Kalau langkah ini dilewati, skill akan memeriksa konektor terlebih dahulu: agen yang bisa menambahkan server MCP akan menambahkannya dan memintamu
masuk; agen lain akan memberi tahu cara menghubungkannya lalu berhenti.

Lihat panduan Suno: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### Cara pakai

**Cukup minta (tanpa instalasi).** Kirim ke agenmu:

> Ekspor Suno 2026 saya untuk Year in Sound dengan konektor Suno.
> 1. Unduh folder skill di https://github.com/UseSuno/skills/tree/main/skills/year-in-sound (SKILL.md dan export.py) lalu ikuti langkah-langkah di SKILL.md-nya.
> 2. Jika kamu belum terhubung ke konektor Suno (Suno MCP, https://api.suno.com/mcp), mulai dari langkah 0 di SKILL.md: tambahkan sendiri jika bisa dan minta saya masuk serta menyetujuinya; jika tidak, beri tahu saya cara menghubungkannya lalu berhenti.
> 3. Setelah selesai, berikan file suno-2026-export.json kepada saya.

**Pasang di Claude** (claude.ai, desktop): aktifkan eksekusi kode di pengaturan, unduh
[`dist/year-in-sound.zip`](dist/year-in-sound.zip), lalu di sidebar pilih Plugins › Add › Upload plugin
(tata letak lama: Customize › Skills). Di chat baru, katakan "Gunakan skill year-in-sound untuk mengekspor Suno 2026 saya."

**Pasang di agen coding** (Claude Code, Codex, Cursor, dan lainnya):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### Apa yang dibaca dan disimpan

- `account-me` sekali: hanya nama tampilan, handle, dan tautan avatar kamu yang disimpan.
- `library-list`: id, tanggal, judul, visibilitas, disukai atau tidak, jumlah putar, jumlah suka, komentar, durasi, model, tipe, gaya, dan tautan sampul setiap lagu.
- Hanya alat baca. Tidak ada yang dibuat, disukai, dipublikasikan, atau diubah, dan tidak ada yang dikirim ke mana pun.
- Hasil ekspor tidak berisi lirik: halaman rekap melewatkan adegan liriknya. Ekstensi browser Backup Manager for Suno juga bisa mengekspor lirik.

### File

- `skills/year-in-sound/SKILL.md`: langkah-langkah untuk agen (24 segmen setengah bulan dibaca secara paralel).
- `skills/year-in-sound/export.py`: membuat file; hanya pustaka standar Python 3.
- `dist/year-in-sound.zip`: folder yang sama, dikemas untuk diunggah ke Claude.
- `tests/skill_export_check.py`: menjalankan `export.py` dengan pustaka simulasi (lagu karangan).
