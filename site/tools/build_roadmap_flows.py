"""Generate or check source flowcharts without changing the teaching prose."""

import argparse
import json
from pathlib import Path, PurePosixPath

import markdown

import build_site as site


def generate(root, check=False):
    release = json.loads((root / "site" / "data" / "catalogue-release.json").read_text(encoding="utf-8"))
    paths = set()
    deferred = {e["id"]: e["reason"] for e in release.get("deferred_credentials", [])}
    exclusions = {}
    for name in release["manifests"]:
        manifest = root / Path(site.public_path(name))
        for entry in json.loads(manifest.read_text(encoding="utf-8"))["credentials"]:
            path = PurePosixPath(site.public_path(entry["roadmap"])).with_name("ROADMAP.md")
            paths.add(str(path))
            if entry["id"] in deferred:
                exclusions.setdefault(str(path), set()).add(deferred[entry["id"]])
    changed = []
    replacements = []
    for name in sorted(paths):
        path = root / Path(name)
        if path.is_symlink() or any(site.redirected(p) for p in path.parents if p != root.parent):
            raise ValueError(f"Redirected roadmap source: {name}")
        source = path.read_text(encoding="utf-8-sig")
        index = site.DocumentIndex()
        index.feed(markdown.markdown(site.flows.strip_managed(source),
                   extensions=["tables", "fenced_code", "sane_lists", site.HeadingExtension()]))
        updated = site.flows.update_source(source, index.headings,
                                           sorted(exclusions.get(name, ())))
        if source != updated:
            changed.append(name)
            replacements.append((path, updated))
    if not check:
        for path, updated in replacements:
            path.write_text(updated, encoding="utf-8", newline="\n")
    print(f"{len(paths)} roadmap flows; {len(changed)} {'stale' if check else 'updated'}")
    if check and changed:
        raise ValueError("Stale roadmap flowcharts: " + ", ".join(changed))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    try:
        generate(site.ROOT, args.check)
    except (ValueError, KeyError, OSError) as exc:
        raise SystemExit(f"Roadmap flow generation failed: {exc}") from exc


if __name__ == "__main__":
    main()
