<!-- Languages -->
[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Português (Brasil)](README.pt-BR.md) · [Português (Portugal)](README.pt-PT.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk bokmål](README.nb.md) · [Polski](README.pl.md) · [Čeština](README.cs.md) · [Magyar](README.hu.md) · [Română](README.ro.md) · [Ελληνικά](README.el.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [עברית](README.he.md) · [हिन्दी](README.hi.md) · **ไทย** · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

# UseSuno skills

[Agent Skills](https://agentskills.io) จาก UseSuno แต่ละโฟลเดอร์ใน `skills/` คือหนึ่ง skill

| Skill | ทำอะไร |
| --- | --- |
| [`year-in-sound`](skills/year-in-sound) | ส่งออกเพลง Suno ปี 2026 ของคุณผ่านตัวเชื่อมต่อ Suno เป็นไฟล์ที่หน้าสรุปประจำปี Year in Sound ใช้เปิด |

ติดตั้ง skill เดียวในเอเจนต์เขียนโค้ด (Claude Code, Codex, Cursor และอื่นๆ) ด้วย
`npx skills add UseSuno/skills --skill <name>` หรือติดตั้งทั้งหมดด้วย `npx skills add UseSuno/skills`
สำหรับ Claude (claude.ai, เดสก์ท็อป) แต่ละ skill มีไฟล์ zip แยกไว้ใน [`dist/`](dist) ด้วย

## year-in-sound

ส่งออกเพลง Suno ปี 2026 ของคุณผ่านตัวเชื่อมต่อ Suno (Suno MCP) เป็น `suno-2026-export.json`
ซึ่งเป็นไฟล์ที่หน้าสรุปประจำปี **Year in Sound** ใช้เปิด เอเจนต์ AI ของคุณทำหน้าที่แค่เรียกตัวเชื่อมต่อ
ส่วน `export.py` จะรวมผลลัพธ์ ลบรายการซ้ำ เก็บเฉพาะปี 2026 และตรวจว่าไม่มีอะไรตกหล่น

ไฟล์อยู่กับคุณเท่านั้น หน้าสรุปจะอ่านไฟล์ในเบราว์เซอร์ของคุณและไม่อัปโหลดไปที่ไหนเลย

### สิ่งที่ต้องมี

- เอเจนต์ AI ที่รันโค้ดได้ (Claude, Claude Code, Codex, Cursor และอื่นๆ)
- ตัวเชื่อมต่ออย่างเป็นทางการของ Suno (Suno MCP) `https://api.suno.com/mcp` ซึ่งยังเป็นเบต้า บัญชี Suno ของคุณต้องได้รับอนุมัติให้ใช้ก่อน
  ไม่ต้องใช้ API key และไม่ต้องดาวน์โหลดอะไรเพิ่ม อย่าใช้เซิร์ฟเวอร์ "Suno MCP" ของบุคคลที่สาม

### เชื่อมต่อ Suno

- **Claude** (claude.ai, เดสก์ท็อป): Customize › Connectors › + › Add custom connector ตั้งชื่อว่า `Suno`
  ใส่ `https://api.suno.com/mcp` กดเชื่อมต่อ ลงชื่อเข้าใช้ Suno แล้วอนุมัติ จากนั้นเริ่มแชตใหม่
- **Claude Code**: รัน `claude mcp add --transport http suno https://api.suno.com/mcp` แล้วพิมพ์ `/mcp` ในเซสชันเพื่อลงชื่อเข้าใช้
- **เอเจนต์อื่นๆ**: เพิ่มเซิร์ฟเวอร์ HTTP MCP ด้วยที่อยู่เดียวกันในการตั้งค่าของเอเจนต์นั้น

ถ้าข้ามขั้นตอนนี้ไป skill จะตรวจตัวเชื่อมต่อก่อน: เอเจนต์ที่เพิ่มเซิร์ฟเวอร์ MCP เองได้จะเพิ่มให้และขอให้คุณ
ลงชื่อเข้าใช้ ส่วนเอเจนต์อื่นจะบอกวิธีเชื่อมต่อแล้วหยุด

ดูคู่มือของ Suno: [How do I connect Suno MCP (Beta) to an AI assistant?](https://help.suno.com/en/articles/14551425)

### วิธีใช้

**แค่สั่ง (ไม่ต้องติดตั้ง)** ส่งข้อความนี้ให้เอเจนต์ของคุณ:

> ช่วยส่งออก Suno 2026 ของฉันสำหรับ Year in Sound ด้วยตัวเชื่อมต่อ Suno
> 1. ดาวน์โหลดโฟลเดอร์ skill ที่ https://github.com/UseSuno/skills/tree/main/skills/year-in-sound (SKILL.md และ export.py) แล้วทำตามขั้นตอนใน SKILL.md ของโฟลเดอร์นั้น
> 2. ถ้ายังไม่ได้เชื่อมต่อกับตัวเชื่อมต่อ Suno (Suno MCP, https://api.suno.com/mcp) ให้เริ่มจากขั้นตอนที่ 0 ใน SKILL.md: ถ้าเพิ่มเองได้ก็เพิ่มเลย แล้วขอให้ฉันลงชื่อเข้าใช้และอนุมัติ ถ้าทำไม่ได้ ให้บอกวิธีเชื่อมต่อแล้วหยุด
> 3. เมื่อเสร็จแล้ว ส่งไฟล์ suno-2026-export.json ให้ฉัน

**ติดตั้งใน Claude** (claude.ai, เดสก์ท็อป): เปิดการรันโค้ดในการตั้งค่า ดาวน์โหลด
[`dist/year-in-sound.zip`](dist/year-in-sound.zip) แล้วเลือก Plugins › Add › Upload plugin ในแถบด้านข้าง
(เลย์เอาต์แบบเก่า: Customize › Skills) จากนั้นพิมพ์ในแชตใหม่ว่า "ใช้ skill year-in-sound ส่งออก Suno 2026 ของฉัน"

**ติดตั้งในเอเจนต์เขียนโค้ด** (Claude Code, Codex, Cursor และอื่นๆ):

```
npx skills add UseSuno/skills --skill year-in-sound
```

### อ่านอะไรและเก็บอะไร

- `account-me` หนึ่งครั้ง: เก็บแค่ชื่อที่แสดง แฮนเดิล และลิงก์รูปโปรไฟล์
- `library-list`: id วันที่ ชื่อเพลง การมองเห็น คุณกดถูกใจหรือไม่ จำนวนครั้งที่เล่น จำนวนถูกใจ จำนวนความคิดเห็น ความยาว โมเดล ประเภท สไตล์ และลิงก์ปกของแต่ละเพลง
- ใช้เฉพาะเครื่องมือแบบอ่านอย่างเดียว ไม่สร้าง ไม่กดถูกใจ ไม่เผยแพร่ ไม่แก้ไขสิ่งใด และไม่ส่งข้อมูลไปที่ไหน
- ไฟล์ที่ส่งออกไม่มีเนื้อเพลง หน้าสรุปจึงข้ามฉากที่เกี่ยวกับเนื้อเพลง ส่วนส่วนขยายเบราว์เซอร์ Backup Manager for Suno ส่งออกเนื้อเพลงได้ด้วย

### ไฟล์

- `skills/year-in-sound/SKILL.md`: ขั้นตอนสำหรับเอเจนต์ (อ่าน 24 ช่วง ช่วงละครึ่งเดือน พร้อมกัน)
- `skills/year-in-sound/export.py`: สร้างไฟล์ ใช้แค่ไลบรารีมาตรฐานของ Python 3
- `dist/year-in-sound.zip`: โฟลเดอร์เดียวกัน แพ็กไว้สำหรับอัปโหลดขึ้น Claude
- `tests/skill_export_check.py`: รัน `export.py` กับคลังเพลงจำลอง (เพลงสมมติ)
