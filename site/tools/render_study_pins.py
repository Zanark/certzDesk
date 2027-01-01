"""Render the reviewed provider studies for comparison, never over the selected artwork."""

import argparse
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
import subprocess

from PIL import Image

import prepare_badges as badges


def render(asset, details):
    badges.validate_study_design(asset, details)
    profile = details["original_design"]["provider_profile"]
    recipe, operation = badges.STUDY_EDITS[profile]
    previous = details["previous_raster"]
    source = subprocess.check_output([
        "git", "-C", str(badges.ROOT), "show", previous["source_commit"] + ":" + asset])
    if badges.sha256(source) != previous["sha256"]:
        raise ValueError(f"Unrecognized original print: {asset}")
    original = Image.open(BytesIO(source)).convert("RGBA")
    module = import_module("study_pins." + recipe)
    identifier = details["credential_ids"][0]
    if profile in badges.STUDY_MARKS:
        path, digest = badges.STUDY_MARKS[profile]
        mark = (badges.ROOT / path).read_bytes()
        if badges.sha256(mark) != digest:
            raise ValueError(f"Provider mark differs from the approved source: {profile}")
        face = module.render(identifier, original, Image.open(BytesIO(mark)).convert("RGBA"))
    else:
        face = module.render(identifier, original)
    if operation == "inset" and (face.size != original.size or
                                 face.getchannel("A").tobytes() != original.getchannel("A").tobytes()):
        raise ValueError(f"Lettering changed the silhouette: {asset}")
    return face


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New folder for candidate PNGs")
    parser.add_argument("--provider", choices=sorted(badges.STUDY_EDITS))
    args = parser.parse_args()
    args.output.mkdir(parents=True)
    assets = json.loads(badges.PROVENANCE.read_text(encoding="utf-8"))["assets"]
    for asset, details in assets.items():
        design = details.get("original_design", {})
        if design.get("revision") != "provider-study-png-v2":
            continue
        if args.provider and args.provider != design["provider_profile"]:
            continue
        candidate = args.output / Path(asset).name
        render(asset, details).save(candidate, optimize=True)
        if badges.sha256(candidate.read_bytes()) != details["sha256"]:
            print(f"Differs from the selected PNG: {candidate.name}")


if __name__ == "__main__":
    main()
