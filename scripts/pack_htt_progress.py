"""Build the downloadable reader from the exact static site files, without a data copy."""

import argparse
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
ARCHIVE = DOCS / "HTT-Progress.zip"


def standalone():
    def source(name):
        return (DOCS / name).read_text(encoding="utf-8")

    html = source("index.html")
    stylesheet = '<link rel="stylesheet" href="style.css">'
    assert html.count(stylesheet) == 1
    html = html.replace(stylesheet, f'<style>\n{source("style.css")}</style>')
    for filename in ("ledger.js", "corrections.js", "app.js"):
        url = filename + ("?v=2" if filename == "app.js" else "")
        tag = f'<script src="{url}"></script>'
        js = source(filename)
        assert html.count(tag) == 1 and "</script" not in js.lower()
        html = html.replace(tag, f"<script>\n{js}</script>")
    return html


def archive():
    # Fixed metadata and stored files make this reproducible across zlib versions.
    data = BytesIO()
    with ZipFile(data, "w") as out:
        for name, content in [
            ("HTT-Progress.html", standalone()),
            ("LICENSE", (ROOT / "LICENSE").read_text(encoding="utf-8")),
        ]:
            info = ZipInfo(name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            out.writestr(info, content.encode("utf-8"))
    return data.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    if parser.parse_args().check:
        if ARCHIVE.read_bytes() != archive():
            raise SystemExit("Refresh the download with python3 scripts/pack_htt_progress.py")
    else:
        ARCHIVE.write_bytes(archive())
