<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · [ไทย](README.th.md) · **Tiếng Việt** · [Bahasa Indonesia](README.id.md)

# UseSuno skills

[Agent Skills](https://agentskills.io) của UseSuno. Mỗi thư mục trong `skills/` là một skill.

| Skill | Chức năng |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | Xuất các bài hát Suno năm 2026 của bạn, qua trình kết nối Suno, thành tệp mà trang tổng kết Year in Sound sẽ mở. |

Cài một skill vào agent lập trình (Claude Code, Codex, Cursor và các công cụ khác) bằng
`npx skills add UseSuno/skills --skill <name>`, hoặc cài tất cả bằng `npx skills add UseSuno/skills`.
Với Claude (claude.ai, ứng dụng máy tính), mỗi skill cũng được đóng gói thành tệp zip trong [`dist/`](dist).

## year-in-sound

Xuất các bài hát Suno năm 2026 của bạn, qua trình kết nối Suno (Suno MCP), thành `suno-2026-export.json`:
tệp mà trang tổng kết **Year in Sound** sẽ mở. AI agent của bạn chỉ gọi trình kết nối;
`export.py` gộp kết quả, loại bỏ trùng lặp, chỉ giữ lại năm 2026 và kiểm tra để không bỏ sót gì.

Tệp luôn nằm trong tay bạn. Trang tổng kết đọc tệp ngay trong trình duyệt của bạn và không bao giờ tải nó lên.

### Bạn cần gì

- Một AI agent có thể chạy mã (Claude, Claude Code, Codex, Cursor và các công cụ khác).
- Trình kết nối chính thức của Suno (Suno MCP), `https://api.suno.com/mcp`. Trình kết nối đang ở giai đoạn beta: tài khoản Suno của bạn phải được duyệt để dùng.
  Không cần khóa API và không cần tải thêm gì. Đừng dùng các máy chủ "Suno MCP" của bên thứ ba.

### Kết nối Suno

- **Claude** (claude.ai, ứng dụng máy tính): Customize › Connectors › + › Add custom connector. Đặt tên là `Suno`,
  nhập `https://api.suno.com/mcp`, kết nối, đăng nhập Suno và cấp quyền. Bắt đầu một cuộc trò chuyện mới.
- **Claude Code**: chạy `claude mcp add --transport http suno https://api.suno.com/mcp`, rồi gõ `/mcp` trong một phiên để đăng nhập.
- **Các agent khác**: thêm một máy chủ HTTP MCP với cùng địa chỉ trong phần cài đặt của chúng.

Nếu bạn bỏ qua bước này, skill sẽ kiểm tra trình kết nối trước: agent nào tự thêm được máy chủ MCP sẽ tự thêm và nhờ bạn
đăng nhập; các agent khác sẽ hướng dẫn bạn cách kết nối rồi dừng lại.

Xem hướng dẫn của Suno: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### Cách dùng

**Chỉ cần nhờ (không cần cài đặt).** Gửi cho agent của bạn:

> Hãy xuất Suno 2026 của tôi cho Year in Sound bằng trình kết nối Suno.
> 1. Tải thư mục skill tại https://github.com/UseSuno/skills/tree/main/skills/year-in-sound (SKILL.md và export.py) và làm theo các bước trong SKILL.md của nó.
> 2. Nếu bạn chưa kết nối với trình kết nối Suno (Suno MCP, https://api.suno.com/mcp), hãy bắt đầu từ bước 0 của SKILL.md: nếu được thì tự thêm nó và nhờ tôi đăng nhập, cấp quyền; nếu không thì hướng dẫn tôi cách kết nối rồi dừng lại.
> 3. Khi xong, hãy gửi cho tôi tệp suno-2026-export.json.

**Cài vào Claude** (claude.ai, ứng dụng máy tính): bật chạy mã trong phần cài đặt, tải
[`dist/year-in-sound.zip`](dist/year-in-sound.zip), rồi trong thanh bên chọn Plugins › Add › Upload plugin
(bố cục cũ: Customize › Skills). Trong một cuộc trò chuyện mới, hãy nói "Dùng skill year-in-sound để xuất Suno 2026 của tôi."

**Cài vào agent lập trình** (Claude Code, Codex, Cursor và các công cụ khác):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### Đọc gì và giữ lại gì

- `account-me` một lần: chỉ giữ lại tên hiển thị, handle và liên kết ảnh đại diện của bạn.
- `library-list`: id, ngày, tiêu đề, chế độ hiển thị, bạn đã thích hay chưa, lượt phát, lượt thích, bình luận, thời lượng, mô hình, loại, phong cách và liên kết ảnh bìa của từng bài hát.
- Chỉ dùng công cụ đọc. Không tạo, thích, đăng hay thay đổi gì cả, và không gửi gì đi đâu.
- Tệp xuất không có lời bài hát: trang tổng kết sẽ bỏ qua các cảnh về lời bài hát. Tiện ích trình duyệt Backup Manager for Suno xuất được cả lời bài hát.

### Tệp

- `skills/year-in-sound/SKILL.md`: các bước dành cho agent (24 khoảng nửa tháng, đọc song song).
- `skills/year-in-sound/export.py`: tạo tệp; chỉ dùng thư viện chuẩn của Python 3.
- `dist/year-in-sound.zip`: cùng thư mục đó, được đóng gói để tải lên Claude.
- `tests/skill_export_check.py`: chạy `export.py` trên một thư viện mô phỏng (bài hát bịa ra).
