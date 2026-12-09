#!/usr/bin/env python3
"""Build the Year in Sound export file from Suno library-list pages, without retyping any song.

The AI agent only calls the Suno connector. Many agents (Claude Code, for one) save a large tool result to a file and show its
path; this script reads those files as they are, merges, de-duplicates and trims the songs, and writes the compact file the
Year in Sound page opens. Standard library only, Python 3.8+.

  python3 export.py --profile profile.json --out suno-2026-export.json PATH [PATH ...]

PATH may be a file, a folder (searched recursively) or a glob. A file may hold a library-list result as returned
({"items": [...], "next_cursor": ...}), that result wrapped by the agent (a list of {"type": "text", "text": "<json>"} blocks,
or {"content": [...]}), a bare list of songs, or one page saved by hand as rows in the export's own order
({"next_cursor": ..., "rows": [[...], ...]}).

Completeness: a segment that stops before its start while its last page still has a next_cursor is reported. A page skipped
in the middle of a segment cannot be seen from the results alone, so every call's result has to be in the files.
Nothing is sent anywhere: the script only reads the files you give it and writes --out.
"""
import argparse, base64, datetime as dt, glob, json, os, sys, time

YEAR = 2026
FIELDS = ["id", "created_at", "title", "visibility", "liked", "play_count", "like_count", "comment_count",
          "duration", "model", "type", "style", "cover_image_url"]
META = {"duration", "model", "type", "style"}
STYLE_CHARS = None   # the whole style text: the page finds styles anywhere in it (a 120-character cut lost a third of one style's songs)
LOWER = "2025-12-31T00:00:00+00:00"          # reading stops below this; the page decides the year in the person's own time zone
UPPER = "2027-01-02T00:00:00+00:00"
# the starts of the 24 half-month segments in SKILL.md (the first one reads down to LOWER); a segment's bookmark is the next start
STARTS = [f"{YEAR}-{m:02d}-{d:02d}T00:00:00+00:00" for m in range(1, 13) for d in (1, 16)]
ENDS = STARTS[1:] + [f"{YEAR + 1}-01-01T12:00:00+00:00"]


def ts(s):
    """ISO time (with Z or an offset) to epoch seconds; None when it is not a time."""
    if not isinstance(s, str):
        return None
    try:
        return dt.datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()
    except ValueError:
        return None


T_LOWER, T_UPPER = ts(LOWER), ts(UPPER)
T_STARTS, T_ENDS = [ts(s) for s in STARTS], [ts(s) for s in ENDS]
T_STARTS[0] = T_LOWER


def is_song(x):
    """A song as library-list returns it (other tools' results in the same folder are left alone)."""
    return isinstance(x, dict) and isinstance(x.get("id"), str) and ts(x.get("created_at")) is not None and isinstance(x.get("metadata"), dict)


def pages_in(obj, found, depth=0):
    """Every library-list page (or bare list of songs, or rows) inside obj, unwrapping JSON held in text fields."""
    if depth > 6:
        return
    if isinstance(obj, str):
        s, dec, i = obj.strip(), json.JSONDecoder(), 0
        while i < len(s) and s[i] in "[{":           # a text block may hold a JSON value followed by more text or more JSON
            try:
                v, end = dec.raw_decode(s, i)
            except ValueError:
                break
            pages_in(v, found, depth + 1)
            i = end
            while i < len(s) and s[i] not in "[{":
                i += 1
        return
    if isinstance(obj, dict):
        if isinstance(obj.get("items"), list) and (not obj["items"] or any(is_song(x) for x in obj["items"])):
            found.append({"items": [x for x in obj["items"] if is_song(x)], "next_cursor": obj.get("next_cursor"), "kind": "page"})
            return
        if isinstance(obj.get("rows"), list):
            fl = obj.get("fields") if isinstance(obj.get("fields"), list) else FIELDS
            # a page the agent saved by hand as rows keeps its next_cursor, so it still counts in the completeness check
            found.append({"items": [row_to_song(r, fl) for r in obj["rows"] if isinstance(r, list)], "next_cursor": obj.get("next_cursor"),
                          "kind": "page" if "next_cursor" in obj else "rows"})
            return
        if "display_name" in obj and "handle" in obj and "items" not in obj:
            found.append({"profile": obj, "kind": "profile"})
            return
        for v in obj.values():
            pages_in(v, found, depth + 1)
        return
    if isinstance(obj, list):
        for v in obj:
            pages_in(v, found, depth + 1)


def row_to_song(r, fl):
    o = {"metadata": {}}
    for k, v in zip(fl, r):
        (o["metadata"] if k in META else o)[k] = v
    return o


def files_from(paths, since_hours):
    out, cutoff = [], time.time() - since_hours * 3600 if since_hours else 0
    for p in paths:
        hits = glob.glob(os.path.expanduser(p)) or [p]
        for h in hits:
            if os.path.isdir(h):
                for root, _, names in os.walk(h):
                    for n in names:
                        f = os.path.join(root, n)
                        if n.endswith((".json", ".txt")) and os.path.getmtime(f) >= cutoff:
                            out.append(f)
            elif os.path.isfile(h):
                out.append(h)
            else:
                print(f"not found: {h}", file=sys.stderr)
    return sorted(set(out))


def song_row(x):
    m = x.get("metadata") if isinstance(x.get("metadata"), dict) else {}
    row = [x.get(k) if k not in META else m.get(k, x.get(k)) for k in FIELDS]
    i, c = FIELDS.index("style"), FIELDS.index("cover_image_url")
    st = row[i]
    row[i] = (st[:STYLE_CHARS] if STYLE_CHARS else st) if isinstance(st, str) else None
    # most covers are https://cdn1.suno.ai/image_<id>.jpeg, which the page rebuilds from the id; only other links are kept
    if row[c] == f"https://cdn1.suno.ai/image_{x.get('id')}.jpeg":
        row[c] = None
    return row


def order_key(x):
    return (ts(x["created_at"]), x["id"])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+", help="files, folders or globs holding library-list results")
    ap.add_argument("--out", default="suno-2026-export.json")
    ap.add_argument("--profile", help="account-me result (only display_name, handle and avatar_url are kept)")
    ap.add_argument("--tz", help="the person's IANA time zone; leave out to let their browser decide")
    ap.add_argument("--since-hours", type=float, default=0, help="in folders, only read files changed within this many hours")
    a = ap.parse_args()

    files = files_from(a.paths + ([a.profile] if a.profile else []), a.since_hours)
    found, unreadable = [], 0
    for f in files:
        try:
            with open(f, encoding="utf-8") as fh:
                pages_in(json.load(fh), found)
        except (ValueError, UnicodeDecodeError, OSError):
            unreadable += 1
    pages = [p for p in found if p["kind"] != "profile"]
    prof = next((p["profile"] for p in found if p["kind"] == "profile"), None)

    # library-liked has the same shape but holds other people's songs: with a profile, keep only the person's own
    own = (prof or {}).get("handle")
    songs, others = {}, 0
    for p in pages:
        kept = []
        for x in p["items"]:
            if own and x.get("handle") not in (None, own):
                others += 1
                continue
            kept.append(x)
            songs[x["id"]] = x
        p["items"] = kept
    all_sorted = sorted(songs.values(), key=order_key, reverse=True)
    keep = [x for x in all_sorted if T_LOWER <= ts(x["created_at"]) < T_UPPER]
    if not keep:
        sys.exit(f"No 2026 songs found in {len(files)} files ({len(pages)} pages). Point the script at the saved library-list results.")

    # Was every segment read down to its start? A page that ends above its segment's start with more to come must be followed by
    # a page that starts at the very next song. Segment pages that start at a bookmark begin at that same song too, so they are counted.
    nxt = {x["id"]: all_sorted[i + 1] if i + 1 < len(all_sorted) else None for i, x in enumerate(all_sorted)}
    starts_with = {}
    for p in pages:
        if p["kind"] == "page" and p["items"]:
            first = max(p["items"], key=order_key)["id"]
            starts_with[first] = starts_with.get(first, 0) + 1
    seg_of = lambda t: max([i for i, s in enumerate(T_STARTS) if s <= t] or [0])
    segmented = sum(1 for e in T_ENDS[:-1] if any(ts(x["created_at"]) < e for x in all_sorted)) > 0 and len(starts_with) > 1
    loose = []
    for p in pages:
        if p["kind"] != "page" or not p["items"] or not p["next_cursor"]:
            continue
        last = min(p["items"], key=order_key)
        t_last = ts(last["created_at"])
        if t_last < T_LOWER or t_last < T_STARTS[seg_of(ts(max(p["items"], key=order_key)["created_at"]))]:
            continue                                  # this page already reached its segment's start
        n = nxt[last["id"]]
        if n is None:
            loose.append(last["created_at"])
            continue
        want = 1 + (sum(1 for e in T_ENDS if ts(n["created_at"]) < e <= t_last) if segmented else 0)
        if starts_with.get(n["id"], 0) < want:
            loose.append(last["created_at"])
    reached_bottom = any(ts(x["created_at"]) < T_LOWER for x in all_sorted) or any(
        p["kind"] == "page" and p["items"] and not p["next_cursor"] for p in pages)
    checkable = any(p["kind"] == "page" for p in pages)
    complete = bool(checkable and reached_bottom and not loose)

    out = {"source": "Suno MCP library-list", "format": 2,
           "exportedAt": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
           "year": YEAR, "complete": complete}
    if a.tz:
        out["timeZone"] = a.tz
    if prof:
        out["profile"] = {k: prof.get(k) for k in ("display_name", "handle", "avatar_url") if prof.get(k) is not None}
    out["fields"] = FIELDS
    out["rows"] = [song_row(x) for x in keep]
    with open(a.out, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, separators=(",", ":"))

    per = {}
    for x in keep:
        k = x["created_at"][:7]
        per[k] = per.get(k, 0) + 1
    print(f"Wrote {a.out}: {len(keep)} songs, {keep[-1]['created_at'][:10]} to {keep[0]['created_at'][:10]}, "
          f"{os.path.getsize(a.out) // 1024} KB, from {len(pages)} pages in {len(files)} files"
          + (f" ({unreadable} files skipped)" if unreadable else "") + (f"; left out {others} songs by other people" if others else "") + ".")
    print("Songs per month: " + ", ".join(f"{k} {v}" for k, v in sorted(per.items())))
    print("Profile: " + ("kept display_name, handle, avatar_url" if prof else "none found (pass --profile)"))
    if not checkable:
        print("Complete: unknown (these files carry no paging bookmarks), written as false.")
    elif loose:
        print(f"Complete: NO. {len(loose)} page(s) stop before their segment's start, last songs at: " + ", ".join(sorted(loose)[:8])
              + ". Read on from those pages' next_cursor, save the results and run the script again with them.")
    elif not reached_bottom:
        print("Complete: NO. Nothing older than 2025-12-31 was read yet; finish the first segment (2026-01-01).")
    else:
        print("Complete: yes.")


if __name__ == "__main__":
    main()
