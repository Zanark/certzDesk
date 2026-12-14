"""Maintain repository links in a copy of the frozen report without rerendering it."""

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
from urllib.parse import quote, unquote, urlsplit, urlunsplit


ROOT = Path(__file__).resolve().parents[2]
PREFIX = "https://github.com/Zanark/certzDesk/blob/main/"
SOURCE = "certz/2027/editions/2026-12-12/report.pdf"
OUTPUT = "certz/2027/report.pdf"


def relocated_url(uri, root=ROOT):
    if not uri.startswith(PREFIX):
        return uri
    parts = urlsplit(uri)
    relative = unquote(parts.path.removeprefix("/Zanark/certzDesk/blob/main/"))
    path = PurePosixPath(relative)
    if (path.is_absolute() or str(path) != relative or "\\" in relative
            or any(p.startswith(".") for p in path.parts)):
        raise ValueError(f"Unsafe repository link: {uri}")
    for candidate in (root / relative, root / "certz" / relative, root / "site" / relative):
        if candidate.is_file() and candidate.resolve().is_relative_to(root.resolve()):
            target = candidate.relative_to(root).as_posix()
            return urlunsplit(("https", "github.com", "/Zanark/certzDesk/blob/main/"
                              + quote(target, safe="/"), parts.query, parts.fragment))
    raise ValueError(f"Missing relocated repository link: {uri}")


def repair(root=ROOT, check=False):
    import fitz

    source, output = root / SOURCE, root / OUTPUT
    source_bytes = source.read_bytes()
    changed = []
    with fitz.open(stream=source_bytes, filetype="pdf") as original:
        if not check:
            with fitz.open(stream=source_bytes, filetype="pdf") as copy:
                for number, page in enumerate(copy):
                    for link in page.get_links():
                        if not link.get("uri"):
                            continue
                        updated = relocated_url(link["uri"], root)
                        if updated != link["uri"]:
                            changed.append({"page": number + 1, "from": link["uri"], "to": updated})
                            page.update_link(dict(link, uri=updated))
                copy.save(output, garbage=4, deflate=True, no_new_id=True)
        with fitz.open(output) as current:
            if len(current) != len(original) or current.get_toc() != original.get_toc():
                raise ValueError("Report pages or outline changed during link maintenance")
            for old_page, new_page in zip(original, current):
                if (old_page.get_text() != new_page.get_text()
                        or old_page.rect != new_page.rect
                        or old_page.get_pixmap().samples != new_page.get_pixmap().samples):
                    raise ValueError(f"Report page appearance changed: {old_page.number + 1}")
                before, after = old_page.get_links(), new_page.get_links()
                if len(before) != len(after):
                    raise ValueError("Report link count changed")
                for old_link, new_link in zip(before, after):
                    expected = relocated_url(old_link["uri"], root) if old_link.get("uri") else None
                    if (new_link.get("uri") != expected
                            or new_link["kind"] != old_link["kind"]
                            or new_link["from"] != old_link["from"]
                            or new_link.get("page") != old_link.get("page")
                            or new_link.get("to") != old_link.get("to")):
                        raise ValueError("Report link destination or geometry changed unexpectedly")
            pages = len(current)
    if source.read_bytes() != source_bytes:
        raise ValueError("Frozen report changed")
    receipt = {
        "source": SOURCE, "source_sha256": hashlib.sha256(source_bytes).hexdigest(),
        "output": OUTPUT, "output_sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
        "pages": pages, "pixel_identical_pages": pages, "check_only": check,
        "changed_links": changed,
        "scope": "Repository-link maintenance only; original research cutoff, text, pixels and outline unchanged.",
    }
    print(json.dumps(receipt, indent=2))
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    repair(check=parser.parse_args().check)
