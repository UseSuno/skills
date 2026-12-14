---
name: year-in-sound
description: Export the user's 2026 Suno songs through the Suno connector (Suno MCP) into suno-2026-export.json, the file the Year in Sound recap page opens. Use when the user asks to export their Suno 2026, their Suno year, or Year in Sound data, including in Chinese (导出我的 Suno 2026, Suno 年度导出).
---

# Suno 2026 export for Year in Sound

The goal is one file, `suno-2026-export.json`, that the user opens on the Year in Sound page. Your job is only to call the
Suno connector; `export.py` (in this skill's folder) builds the file from the results. Work fast:

- Do not list, quote or summarise songs in the chat.
- Never retype a result that is already saved to a file.
- Use read-only tools only. Do not create, like, publish or change anything, and do not call other tools per song.
- Do not upload the file anywhere.

## 0. Before you start

- This needs the Suno connector (Suno MCP) and the ability to run Python and save files.
- If the Suno tools (`account-me`, `library-list`) are not available, set up the connector first. It is Suno's
  official MCP server at `https://api.suno.com/mcp` (in beta: the user's Suno account must have been approved for it).
  No API key and no other download is needed.
  - If you can add MCP servers yourself (Claude Code: `claude mcp add --transport http suno https://api.suno.com/mcp`;
    other coding agents: their own "add an HTTP MCP server" setting), add it, then ask the user to sign in to Suno and
    approve it (Claude Code: run `/mcp`), and continue once the Suno tools work. A new session may be needed.
  - Otherwise (Claude on the web or desktop, ChatGPT and other chat apps), tell the user: open the app's connector
    settings (Claude: Customize › Connectors › + › Add custom connector), name it Suno, enter
    `https://api.suno.com/mcp`, sign in to Suno and approve, then start a new chat and ask again. Then stop.
  - Do not use third-party "Suno MCP" servers or API keys.
- Reply in the user's language.

## 1. Profile

Call `account-me` once. Write `profile.json` with only `display_name`, `handle` and `avatar_url` from it.

## 2. Read the library in 24 segments, in parallel

2026 is split into half-month segments. Start each one with `library-list`, `limit` 50, `cursor` set to the segment's
bookmark, and run as many segments at the same time as you can. The list is newest first. Keep paging each segment with
the `next_cursor` it returns until a page contains a song older than the segment's start, or `next_cursor` is empty.
The first segment (2026-01-01) runs until a song older than 2025-12-31 appears.

| segment start | bookmark |
|---|---|
| 2026-01-01 | `eyJjcmVhdGVkX2F0IjogIjIwMjYtMDEtMTZUMDA6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |
| 2026-01-16 | `eyJjcmVhdGVkX2F0IjogIjIwMjYtMDItMDFUMDA6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |
| 2026-02-01 | `eyJjcmVhdGVkX2F0IjogIjIwMjYtMDItMTZUMDA6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |
| 2026-02-16 | `eyJjcmVhdGVkX2F0IjogIjIwMjYtMDMtMDFUMDA6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |
| 2026-03-01 | `eyJjcmVhdGVkX2F0IjogIjIwMjYtMDMtMTZUMDA6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |
| 2026-03-16 | `eyJjcmVhdGVkX2F0IjogIjIwMjYtMDQtMDFUMDA6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |
| 2026-04-01 | `eyJjcmVhdGVkX2F0IjogIjIwMjYtMDQtMTZUMDA6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |
| 2026-04-16 | `eyJjcmVhdGVkX2F0IjogIjIwMjYtMDUtMDFUMDA6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |
| 2026-05-01 | `eyJjcmVhdGVkX2F0IjogIjIwMjYtMDUtMTZUMDA6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |
| 2026-05-16 | `eyJjcmVhdGVkX2F0IjogIjIwMjYtMDYtMDFUMDA6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |
| 2026-06-01 | `eyJjcmVhdGVkX2F0IjogIjIwMjYtMDYtMTZUMDA6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |
| 2026-06-16 | `eyJjcmVhdGVkX2F0IjogIjIwMjYtMDctMDFUMDA6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |
| 2026-07-01 | `eyJjcmVhdGVkX2F0IjogIjIwMjYtMDctMTZUMDA6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |
| 2026-07-16 | `eyJjcmVhdGVkX2F0IjogIjIwMjYtMDgtMDFUMDA6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |
| 2026-08-01 | `eyJjcmVhdGVkX2F0IjogIjIwMjYtMDgtMTZUMDA6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |
| 2026-08-16 | `eyJjcmVhdGVkX2F0IjogIjIwMjYtMDktMDFUMDA6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |
| 2026-09-01 | `eyJjcmVhdGVkX2F0IjogIjIwMjYtMDktMTZUMDA6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |
| 2026-09-16 | `eyJjcmVhdGVkX2F0IjogIjIwMjYtMTAtMDFUMDA6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |
| 2026-10-01 | `eyJjcmVhdGVkX2F0IjogIjIwMjYtMTAtMTZUMDA6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |
| 2026-10-16 | `eyJjcmVhdGVkX2F0IjogIjIwMjYtMTEtMDFUMDA6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |
| 2026-11-01 | `eyJjcmVhdGVkX2F0IjogIjIwMjYtMTEtMTZUMDA6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |
| 2026-11-16 | `eyJjcmVhdGVkX2F0IjogIjIwMjYtMTItMDFUMDA6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |
| 2026-12-01 | `eyJjcmVhdGVkX2F0IjogIjIwMjYtMTItMTZUMDA6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |
| 2026-12-16 | `eyJjcmVhdGVkX2F0IjogIjIwMjctMDEtMDFUMTI6MDA6MDArMDA6MDAiLCAiY2xpcF9pZCI6ICJmZmZmZmZmZi1mZmZmLWZmZmYtZmZmZi1mZmZmZmZmZmZmZmYifQ==` |

A bookmark is base64 of `{"created_at": "<time>", "clip_id": "ffffffff-ffff-ffff-ffff-ffffffffffff"}`: the list continues
below that time. If a call with a bookmark fails, or returns songs clearly outside its segment, stop segmenting: page from
the first page (no `cursor`) with `next_cursor` until a song older than 2025-12-31 appears or `next_cursor` is empty.

## 3. Where the results are

- If your environment saved a result to a file and showed you its path, just keep the path (or its folder).
- If a result came back inline instead, save that page yourself as `suno-pages/<segment start>-<n>.json`:
  `{"next_cursor": <as returned, or null>, "rows": [[id, created_at, title, visibility, liked, play_count, like_count, comment_count, duration, model, type, style, cover_image_url], ...]}`,
  values exactly as returned (`duration`, `model`, `type`, `style` come from `metadata`). Keep the first 300 characters of `style`;
  write null for `cover_image_url` when it is exactly `https://cdn1.suno.ai/image_<the song's id>.jpeg`, otherwise copy it.
- Every call's result must end up in a file: a page left out in the middle of a segment cannot be detected later.

## 4. Build the file

```
python3 <this skill's folder>/export.py --profile profile.json --out suno-2026-export.json <saved result paths or folders> suno-pages
```

Add `--tz <IANA time zone>` only if you know the user's time zone; otherwise their browser decides. If the script says
`Complete: NO`, continue the segments it names from those pages' `next_cursor`, save the results, and run it again.

## 5. Hand over

Save `suno-2026-export.json` where the user can download it (the folder your environment offers for downloads, if it has one), give it to them, and tell them the script's summary line (songs, date range, complete or not). They
open it on the Year in Sound page with "Open my file"; it is read in their browser and never uploaded.
