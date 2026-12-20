"""Buduje e-book CCDV-P z rozdziałów w rozdzialy/*.md.

Wynik:
  CCDV-P_przygotowanie.epub   – e-book (EPUB 3, bez zewnętrznych bibliotek)
  CCDV-P_przygotowanie.md     – cała książka w jednym pliku Markdown
  audio/NN_<rozdzial>.txt     – czysty tekst per rozdział, gotowy do syntezy mowy (TTS)

Uruchomienie:  python build_ebook.py
"""

from __future__ import annotations

import html
import re
import uuid
import zipfile
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).parent
SRC = HERE / "rozdzialy"
AUDIO = HERE / "audio"
TITLE = "Claude Certified Developer – Professional. Przygotowanie do egzaminu"
SHORT = "CCDV-P_przygotowanie"
AUTHOR = "Materiały do nauki"
LANG = "pl"


def parse(md: str) -> list[tuple[str, str]]:
    """Zwraca listę bloków (typ, tekst): h1/h2/h3/p."""
    blocks = []
    for chunk in re.split(r"\n\s*\n", md.strip()):
        chunk = " ".join(line.strip() for line in chunk.splitlines())
        m = re.match(r"^(#{1,3})\s+(.*)$", chunk)
        blocks.append((f"h{len(m.group(1))}", m.group(2)) if m else ("p", chunk))
    return blocks


def to_xhtml(blocks: list[tuple[str, str]], title: str) -> str:
    body = "\n".join(f"<{t}>{html.escape(x)}</{t}>" for t, x in blocks)
    return f"""<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="{LANG}" xml:lang="{LANG}">
<head><meta charset="utf-8"/><title>{html.escape(title)}</title><link rel="stylesheet" href="style.css"/></head>
<body>
{body}
</body>
</html>
"""


def to_tts(blocks: list[tuple[str, str]]) -> str:
    """Nagłówki jako osobne zdania (z kropką = pauza lektora), akapity rozdzielone pustą linią."""
    out = []
    for t, x in blocks:
        if t != "p" and not x.endswith((".", "?", "!")):
            x += "."
        out.append(x)
    return "\n\n".join(out) + "\n"


CSS = """body { font-family: serif; line-height: 1.5; margin: 1em; }
h1 { font-size: 1.6em; margin-top: 1.5em; }
h2 { font-size: 1.3em; margin-top: 1.4em; }
h3 { font-size: 1.1em; margin-top: 1.2em; }
p { text-indent: 0; margin: 0 0 0.8em 0; text-align: justify; }
"""


def main() -> None:
    files = sorted(SRC.glob("*.md"))
    chapters = []
    for i, f in enumerate(files):
        blocks = parse(f.read_text(encoding="utf-8"))
        title = next(x for t, x in blocks if t == "h1")
        chapters.append({"id": f"ch{i:02d}", "file": f"ch{i:02d}.xhtml", "stem": f.stem,
                         "title": title, "blocks": blocks})

    # audiobook: czysty tekst per rozdział
    AUDIO.mkdir(exist_ok=True)
    for old in AUDIO.glob("*.txt"):
        old.unlink()
    for c in chapters:
        (AUDIO / f"{c['stem']}.txt").write_text(to_tts(c["blocks"]), encoding="utf-8")

    # całość w jednym Markdown
    (HERE / f"{SHORT}.md").write_text(
        f"# {TITLE}\n\n" + "\n\n".join(f.read_text(encoding="utf-8").strip().replace("\n# ", "\n## ")
                                       for f in files) + "\n",
        encoding="utf-8")

    # EPUB 3
    book_id = f"urn:uuid:{uuid.uuid5(uuid.NAMESPACE_URL, SHORT)}"
    modified = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    manifest = "\n".join(
        f'<item id="{c["id"]}" href="{c["file"]}" media-type="application/xhtml+xml"/>' for c in chapters)
    spine = "\n".join(f'<itemref idref="{c["id"]}"/>' for c in chapters)
    opf = f"""<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid" xml:lang="{LANG}">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="bookid">{book_id}</dc:identifier>
<dc:title>{html.escape(TITLE)}</dc:title>
<dc:creator>{AUTHOR}</dc:creator>
<dc:language>{LANG}</dc:language>
<meta property="dcterms:modified">{modified}</meta>
</metadata>
<manifest>
<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>
<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>
<item id="css" href="style.css" media-type="text/css"/>
{manifest}
</manifest>
<spine toc="ncx">
{spine}
</spine>
</package>
"""
    nav_items = "\n".join(f'<li><a href="{c["file"]}">{html.escape(c["title"])}</a></li>' for c in chapters)
    nav = f"""<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="{LANG}" xml:lang="{LANG}">
<head><meta charset="utf-8"/><title>Spis treści</title></head>
<body><nav epub:type="toc" id="toc"><h1>Spis treści</h1><ol>
{nav_items}
</ol></nav></body></html>
"""
    ncx_points = "\n".join(
        f'<navPoint id="np{i}" playOrder="{i + 1}"><navLabel><text>{html.escape(c["title"])}</text></navLabel>'
        f'<content src="{c["file"]}"/></navPoint>' for i, c in enumerate(chapters))
    ncx = f"""<?xml version="1.0" encoding="utf-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">
<head><meta name="dtb:uid" content="{book_id}"/></head>
<docTitle><text>{html.escape(TITLE)}</text></docTitle>
<navMap>
{ncx_points}
</navMap>
</ncx>
"""
    container = """<?xml version="1.0" encoding="utf-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles>
</container>
"""
    out = HERE / f"{SHORT}.epub"
    with zipfile.ZipFile(out, "w") as z:
        z.writestr("mimetype", "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        z.writestr("META-INF/container.xml", container, compress_type=zipfile.ZIP_DEFLATED)
        for name, data in (("content.opf", opf), ("nav.xhtml", nav), ("toc.ncx", ncx), ("style.css", CSS)):
            z.writestr(f"OEBPS/{name}", data, compress_type=zipfile.ZIP_DEFLATED)
        for c in chapters:
            z.writestr(f"OEBPS/{c['file']}", to_xhtml(c["blocks"], c["title"]), compress_type=zipfile.ZIP_DEFLATED)

    words = sum(len(x.split()) for c in chapters for _, x in c["blocks"])
    print(f"{out.name}: {len(chapters)} rozdziałów, {words} słów, ok. {words // 140} min audio")


if __name__ == "__main__":
    main()
