#!/usr/bin/env python3
"""Read-only SVG structure checks. Visual inspection remains mandatory."""

import argparse
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

GEOMETRY = {"path", "rect", "circle", "ellipse", "line", "polyline", "polygon", "text"}
FORBIDDEN = {"script", "foreignobject", "iframe", "object", "embed", "feimage"}


def local_name(name):
    return name.rsplit("}", 1)[-1].lower()


def check_file(path, mode, require_outlines=False):
    errors = []
    try:
        data = path.read_bytes()
        if re.search(rb"<!\s*(?:DOCTYPE|ENTITY)\b", data, re.I):
            return ["DOCTYPE/entities are not allowed"]
        root = ET.fromstring(data)
    except (OSError, ET.ParseError) as exc:
        return [f"Unreadable SVG: {exc}"]
    if local_name(root.tag) != "svg":
        return ["Root is not SVG"]
    try:
        box = [float(n) for n in re.split(r"[\s,]+", root.get("viewBox", "").strip())]
        if len(box) != 4 or not all(math.isfinite(n) for n in box) or min(box[2:]) <= 0:
            raise ValueError
    except ValueError:
        errors.append("A finite viewBox with positive width/height is required")
    vector_count = 0
    image_count = 0
    for element in root.iter():
        tag = local_name(element.tag)
        if tag in FORBIDDEN:
            errors.append(f"Unsupported active/opaque content: {tag}")
        if tag in GEOMETRY:
            vector_count += 1
        if tag == "text" and require_outlines:
            errors.append("Live text remains where outlined logo artwork was required")
        if tag == "image":
            image_count += 1
            href = element.get("href", element.get("{http://www.w3.org/1999/xlink}href", ""))
            if not re.match(r"^data:image/(?:png|jpeg|webp);base64,", href, re.I):
                errors.append("Images must be embedded PNG/JPEG/WebP, without external links")
        for attr, value in element.attrib.items():
            key = local_name(attr)
            if key.startswith("on"):
                errors.append(f"Active event attribute: {key}")
            if key == "href" and tag != "image" and not value.startswith("#"):
                errors.append("External or non-fragment link")
            for target in re.findall(r"url\(\s*['\"]?([^)'\"]+)", value, re.I):
                if not target.strip().startswith("#"):
                    errors.append("External or raster CSS URL")
        if tag == "style":
            css = "".join(element.itertext())
            if re.search(r"@import|@font-face|expression\s*\(", css, re.I):
                errors.append("External/embedded CSS dependencies require manual removal or conversion")
            for target in re.findall(r"url\(\s*['\"]?([^)'\"]+)", css, re.I):
                if not target.strip().startswith("#"):
                    errors.append("External or raster CSS URL")
    if mode == "vector" and image_count:
        errors.append(f"Pure vector expected, found {image_count} raster image(s)")
    if not vector_count:
        errors.append("No native vector/text geometry found; an embedded screenshot is insufficient")
    return sorted(set(errors))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=["vector", "mixed"], required=True)
    parser.add_argument("--require-outlines", action="store_true")
    parser.add_argument("paths", nargs="+", type=Path)
    args = parser.parse_args()
    files = set()
    problems = []
    for path in args.paths:
        if path.is_dir():
            matches = [p for p in path.rglob("*") if p.is_file() and p.suffix.lower() == ".svg"]
            if not matches:
                problems.append(f"No SVGs in {path}")
            files.update(matches)
        elif path.is_file() and path.suffix.lower() == ".svg":
            files.add(path)
        else:
            problems.append(f"Not an SVG file/directory: {path}")
    for path in sorted(files):
        errors = check_file(path, args.mode, args.require_outlines)
        if errors:
            problems.extend(f"{path}: {error}" for error in errors)
        else:
            print(f"PASS {path}")
    for problem in problems:
        print(f"FAIL {problem}", file=sys.stderr)
    print(f"Checked {len(files)} SVG file(s). Visual QA still required.")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
