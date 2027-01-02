#!/usr/bin/env python3
"""Bridge between translate-book chunks and two side products: linked footnotes and an Org file.

The upstream translate-book application stays unmodified. This script only reads its
chunks and outputs, and writes beside them:

    align    pair each note marker in translated-range source chunks with the note anchor
             the original EPUB links it to          -> <temp_dir>/marker_alignment.json
    extract  write the source text of those notes, in marker order, as numbered blocks
                                                        -> <temp_dir>/notes_<name>_src.md
    inject   replace the markers in the TRANSLATED chunks with pandoc footnote references
             and append the translated note definitions to the last chunk of the range
    org      concatenate translated chunks and convert them to one Org file with pandoc

Why alignment needs the EPUB: the Calibre conversion turns each note link into a bare
symbol superscript such as `^♦^`. The original EPUB still has `<a href="#filepos...">`
on every marker. Markers are paired by order and by the text right before them; position
alone is not reliable because a section's marker count and note count can differ.

Requires pandoc on PATH (extract, org). No book text is printed to stdout.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
from html import unescape
from pathlib import Path
from zipfile import ZipFile

# Note-marker superscripts. The default is the one symbol this has been verified on; other EPUBs may
# use other symbols, and some books use the same glyphs as content (The Information prints a cipher
# whose dagger and double-dagger became superscripts), so pass --symbols only after checking the EPUB.
MARKER_SYMBOLS = "♦"
MARKER = re.compile(r"\^([" + MARKER_SYMBOLS + r"])\^")
ANCHOR_LINK = re.compile(r'<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>', re.S)
NOTE_ANCHOR = '<p\\b[^>]*id="{tid}"'
NEXT_NOTE_ANCHOR = re.compile(r'<p\b[^>]*id="filepos\d+"')
# Trailing material that the note slice can pick up from the neighbouring page.
TAIL_JUNK = [
    re.compile(r"\n+::: \{#calibre_pb_\d+ \.mbppagebreak\}\n:::\n"),
    re.compile(r'\n+::: \{style="float: none;[^\n]*\}\n\[\*OceanofPDF\.com\*\]\([^)]*\)\n:::\n'),
    re.compile(r"\n+::: \{style=\"float: none;[^\n]*\}\n\s*\n:::\n"),
]
NOTE_LABEL_PREFIX = "note-"


def fail(msg: str) -> None:
    sys.exit(f"booktrans_bridge: {msg}")


def chunk_range(text: str) -> list[int]:
    a, _, b = text.partition("-")
    lo, hi = int(a), int(b or a)
    if hi < lo:
        fail(f"bad range {text!r}")
    return list(range(lo, hi + 1))


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", unescape(s)).lower()
    return re.sub(r"[^a-z0-9]", "", s)


def note_label(name: str, n: int) -> str:
    prefix = re.sub(r"[^A-Za-z0-9]", "", name) or NOTE_LABEL_PREFIX
    return f"{prefix}{n}"


def tail_strip(md: str) -> str:
    md = re.sub(r"\[♦\]\([^)]*\)(\{[^}]*\})?\s*", "", md, count=1) if md.lstrip().startswith("[♦](") else md
    md = re.sub(r'^<a[^>]*>\s*</a>\s*', "", md.lstrip(), count=1)
    for pat in TAIL_JUNK:
        md = pat.sub("\n", md)
    md = re.sub(r"\n+### \[[^\]]*\]\{\.calibre5\} \{#[^}]*\}\n+(\:\:\: [^\n]*\n[ \n]*\:\:\:\n)?", "\n", md)
    return md.strip()


# ---------------------------------------------------------------- align

def cmd_align(args) -> None:
    temp_dir = Path(args.temp_dir)
    numbers = chunk_range(args.chunks)
    global MARKER
    MARKER = re.compile(r"\^([" + re.escape(args.symbols) + r"])\^")
    with ZipFile(args.epub) as z:
        names = z.namelist()
        opf = next(n for n in names if n.endswith(".opf"))
        o = z.read(opf).decode("utf-8", "ignore")
        man: dict[str, str] = {}
        for item in re.findall(r"<item\b[^>]*>", o):
            i = re.search(r'\bid="([^"]+)"', item)
            h = re.search(r'\bhref="([^"]+)"', item)
            if i and h:
                man[i.group(1)] = h.group(1)
        spine = [man[i] for i in re.findall(r'<itemref\b[^>]*idref="([^"]+)"', o) if i in man]
        links: list[tuple[str, str, str]] = []
        for n in spine:
            x = z.read(n).decode("utf-8", "ignore")
            for m in ANCHOR_LINK.finditer(x):
                syms = [ch for ch in re.sub(r"<[^>]+>", "", m.group(2)) if ch in args.symbols]
                if not syms:
                    continue
                pre = re.sub(r"<[^>]+>", "", x[max(0, m.start() - 700):m.start()])
                links.append((m.group(1), syms[0], norm(pre)[-24:]))
    markers: list[tuple[int, str, str]] = []
    for k in numbers:
        s = (temp_dir / f"chunk{k:04d}.md").read_text()
        for m in MARKER.finditer(s):
            markers.append((k, m.group(1), norm(s[max(0, m.start() - 400):m.start()])[-24:]))
    rows: list[dict] = []
    j = 0
    for idx, (k, sym, pre) in enumerate(markers):
        hit = None
        for d in range(args.window):
            c = links[j + d] if j + d < len(links) else None
            if c and c[1] == sym and c[2][-12:] == pre[-12:]:
                hit = j + d
                break
        if hit is not None:
            j = hit + 1
        rows.append({"index": idx, "chunk": k, "sym": sym, "href": links[hit][0] if hit is not None else None})
    # Hand-paired markers: {"<marker index in book order>": "<href from the EPUB>"}. Use when the text before a
    # marker cannot be compared (for example a digit string broken up by glyph images).
    overrides = temp_dir / "marker_overrides.json"
    if overrides.exists():
        with ZipFile(args.epub) as z:
            for idx, href in json.loads(overrides.read_text()).items():
                try:
                    number = int(idx)
                except (TypeError, ValueError):
                    fail(f"invalid override index: {idx!r}")
                if not 0 <= number < len(rows) or rows[number]["href"]:
                    fail(f"override index {idx} is out of range or already aligned")
                filename, sep, target = href.partition("#")
                if not sep or not filename or not target or filename not in z.namelist():
                    fail(f"override {idx} must name an existing EPUB file and anchor")
                content = z.read(filename).decode("utf-8", "ignore")
                if not re.search(r'\bid=["\']' + re.escape(target) + r'["\']', content):
                    fail(f"override {idx} anchor does not exist in {filename}")
                rows[number]["href"] = href
    done = sum(1 for r in rows if r["href"])
    if not done:
        fail(f"no marker in chunks {numbers[0]:04d}..{numbers[-1]:04d} paired with an EPUB link; "
             "align pairs markers in book order, so run it on the whole body range, not a part of it")
    out = temp_dir / "marker_alignment.json"
    out.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n")
    print(f"markers {len(rows)}  aligned {done}  unaligned {len(rows) - done}  -> {out.name}")
    bad: dict[int, int] = {}
    for r in rows:
        if not r["href"]:
            bad[r["chunk"]] = bad.get(r["chunk"], 0) + 1
    if bad:
        print("unaligned per chunk: " + ", ".join(f"chunk{k:04d}×{v}" for k, v in sorted(bad.items())))


# ---------------------------------------------------------------- extract

def cmd_extract(args) -> None:
    temp_dir = Path(args.temp_dir)
    numbers = chunk_range(args.chunks)
    rows = [r for r in json.loads((temp_dir / "marker_alignment.json").read_text()) if r["chunk"] in numbers]
    order = [r["href"].partition("#")[2] for r in rows if r["href"] and "#" in r["href"]]
    texts: dict[str, str] = {}
    with ZipFile(args.epub) as z:
        for n in z.namelist():
            if not n.endswith((".html", ".xhtml")):
                continue
            x = z.read(n).decode("utf-8", "ignore")
            for tid in dict.fromkeys(order):
                m = re.search(NOTE_ANCHOR.format(tid=tid), x)
                if not m:
                    continue
                nxt = NEXT_NOTE_ANCHOR.search(x[m.end():])
                end = m.end() + nxt.start() if nxt else len(x)
                texts[tid] = x[m.start():end]
    distinct = [t for t in dict.fromkeys(order) if t in texts]
    missing = [r["index"] for r in rows if r["href"] and r["href"].partition("#")[2] not in texts]
    blocks = []
    for k, tid in enumerate(distinct, 1):
        md = html_to_md(texts[tid])
        blocks.append(f"<!-- note {k} -->\n{tail_strip(md)}\n")
    src = temp_dir / f"notes_{args.name}_src.md"
    src.write_text("\n".join(blocks))
    (temp_dir / f"notes_{args.name}_map.json").write_text(
        json.dumps({"chunks": numbers, "order": order, "distinct": distinct}, ensure_ascii=False, indent=1))
    print(f"markers with a link {len(order)}  distinct notes {len(distinct)}  -> {src.name}")
    if missing:
        print(f"WARNING: {len(missing)} markers link to a target with no note text (marker indexes {missing[:10]}); "
              "inject will refuse this section until they are resolved")


def html_to_md(html: str) -> str:
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(html)
    try:
        return subprocess.run(["pandoc", "-f", "html", "-t", "markdown", "--wrap=none", f.name],
                              capture_output=True, text=True, check=True).stdout
    finally:
        Path(f.name).unlink()


# ---------------------------------------------------------------- inject

def read_notes(temp_dir: Path, name: str) -> dict[int, str]:
    t = (temp_dir / f"notes_{name}_ko.md").read_text()
    notes: dict[int, str] = {}
    for b in re.split(r"(?=<!-- note \d+ -->)", t):
        if not b.strip():
            continue
        m = re.match(r"<!-- note (\d+) -->", b)
        if not m:
            fail("notes file has a block without a <!-- note N --> marker line")
        notes[int(m.group(1))] = tail_strip(b.split("-->", 1)[1].strip())
    return notes


def cmd_inject(args) -> None:
    temp_dir = Path(args.temp_dir)
    numbers = chunk_range(args.chunks)
    mp = json.loads((temp_dir / f"notes_{args.name}_map.json").read_text())
    if mp.get("chunks") != numbers:
        fail(f"notes_{args.name}_map.json was not extracted for chunks {numbers} "
             f"(it holds {mp.get('chunks')}); run extract for this range first")
    rows = [r for r in json.loads((temp_dir / "marker_alignment.json").read_text()) if r["chunk"] in numbers]
    distinct = mp["distinct"]
    notes = read_notes(temp_dir, args.name)
    if sorted(notes) != list(range(1, len(distinct) + 1)):
        fail(f"notes file has blocks {sorted(notes)}; expected 1..{len(distinct)}")
    bodies = {k: (temp_dir / f"output_chunk{k:04d}.md").read_text() for k in numbers}
    for k, s in bodies.items():
        if f"[^{note_label(args.name, 1)}]" in s or re.search(r"\[\^[A-Za-z0-9]+\]:", s):
            fail(f"output_chunk{k:04d}.md already holds footnote references; inject works on fresh worker output")
    unresolved = [r["index"] for r in rows if not r["href"] or r["href"].partition("#")[2] not in distinct]
    if unresolved and not args.allow_unresolved:
        fail(f"{len(unresolved)} markers in this range have no note ({unresolved[:10]}); "
             "resolve them or pass --allow-unresolved to keep their symbol markers")
    used: list[int] = []
    for k in numbers:
        chapter_rows = [row for row in rows if row["chunk"] == k]
        symbols = {row["sym"] for row in chapter_rows}
        marker = re.compile(r"\^([" + re.escape("".join(sorted(symbols))) + r"])\^") if symbols else None
        matches = list(marker.finditer(bodies[k])) if marker else []
        if [m.group(1) for m in matches] != [row["sym"] for row in chapter_rows]:
            fail(f"output_chunk{k:04d}.md marker sequence differs from alignment; no files written")
        cursor = iter(chapter_rows)
        def rep(m: re.Match) -> str:
            row = next(cursor)
            tid = (row["href"] or "").partition("#")[2]
            if tid not in distinct:
                return m.group(0)
            used.append(distinct.index(tid) + 1)
            return f"[^{note_label(args.name, used[-1])}]"
        if marker:
            bodies[k] = marker.sub(rep, bodies[k])
    missing = [n for n in range(1, len(distinct) + 1) if n not in used]
    if missing:
        fail(f"notes never referenced by a marker: {missing}")
    last = bodies[numbers[-1]].rstrip("\n") + "\n\n"
    last += "\n\n".join(f"[^{note_label(args.name, n)}]: {notes[n]}" for n in sorted(set(used))) + "\n"
    bodies[numbers[-1]] = last
    for k in numbers:
        (temp_dir / f"output_chunk{k:04d}.md").write_text(bodies[k])
    print(f"injected {len(used)} footnote references and {len(set(used))} definitions; "
          f"now record chunks {numbers[0]:04d}..{numbers[-1]:04d} with upstream run_state.py")


# ---------------------------------------------------------------- org

def cmd_org(args) -> None:
    temp_dir = Path(args.temp_dir)
    numbers = chunk_range(args.chunks)
    parts = [(temp_dir / f"output_chunk{k:04d}.md").read_text() for k in numbers]
    body = subprocess.run(["pandoc", "-f", "markdown", "-t", "org", "--wrap=none"],
                          input="\n\n".join(parts), capture_output=True, text=True, check=True).stdout
    head = (f"#+TITLE: {args.title}\n#+AUTHOR: {args.author}\n#+LANGUAGE: ko\n"
            f"#+DATE: {args.date}\n\n")
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(head + body)
    defs = len(re.findall(r"(?m)^\[fn:[^\]]+\]", body))
    refs = len(re.findall(r"\[fn:[^\]]+\]", body)) - defs
    copied = 0
    if args.media:
        import shutil
        for rel in sorted(set(re.findall(r"\[\[file:([^]]+)\]", body))):
            src = temp_dir / rel
            if src.is_file():
                dst = out.parent / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)
                copied += 1
    print(f"org written: {out}  (footnote references {refs}, definitions {defs})"
          + (f"; media files copied beside it: {copied}" if args.media else "; image links stay relative to the temp dir (pass --media to copy them)"))


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("align", help="pair note markers with the EPUB's note anchors")
    a.add_argument("epub"); a.add_argument("temp_dir"); a.add_argument("chunks", help="e.g. 0003-0006")
    a.add_argument("--window", type=int, default=6, help="look-ahead when pairing markers (default 6)")
    a.add_argument("--symbols", default=MARKER_SYMBOLS,
                   help="superscript characters that are note markers in this EPUB (default ♦)")
    a.set_defaults(fn=cmd_align)
    e = sub.add_parser("extract", help="write source notes in marker order")
    e.add_argument("epub"); e.add_argument("temp_dir"); e.add_argument("chunks"); e.add_argument("name")
    e.set_defaults(fn=cmd_extract)
    i = sub.add_parser("inject", help="put translated notes into translated chunks")
    i.add_argument("temp_dir"); i.add_argument("chunks"); i.add_argument("name")
    i.add_argument("--allow-unresolved", action="store_true")
    i.set_defaults(fn=cmd_inject)
    o = sub.add_parser("org", help="convert translated chunks to one Org file")
    o.add_argument("temp_dir"); o.add_argument("chunks"); o.add_argument("out")
    o.add_argument("--title", default=""); o.add_argument("--author", default="")
    o.add_argument("--date", default="")
    o.add_argument("--media", action="store_true", help="copy referenced images next to the Org file")
    o.set_defaults(fn=cmd_org)
    args = p.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
