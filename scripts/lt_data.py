#!/usr/bin/env python3
"""Data manifest/verification and LanguageTool resource import helper.

Usage:
  scripts/lt_data.py manifest <data-dir> [--language CODE] [--source TEXT] [--license TEXT] [--provenance TEXT]
  scripts/lt_data.py verify <data-dir>
  scripts/lt_data.py import --lang CODE --lt-root DIR --data-dir DIR [--force] [--no-manifest]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import sys
from pathlib import Path

MANIFEST = "manifest.json"
SKIP_IMPORT_SUFFIXES = (".class", ".java", ".md", ".html", ".sh", ".pl", ".awk", ".properties")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def iter_files(root: Path):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        for name in sorted(filenames):
            p = Path(dirpath) / name
            if p.name == MANIFEST:
                continue
            if p.is_file():
                yield p.relative_to(root).as_posix(), p


def cmd_manifest(args: argparse.Namespace) -> int:
    root = Path(args.data_dir)
    if not root.is_dir():
        print(f"error: not a directory: {root}", file=sys.stderr)
        return 1
    files = {}
    for rel, p in iter_files(root):
        files[rel] = {"size": p.stat().st_size, "sha256": sha256_file(p)}
    manifest = {
        "format": "liblanguage-data-manifest",
        "format_version": 1,
        "generated_by": "scripts/lt_data.py",
        "language": args.language or root.name,
        "source": args.source or "LanguageTool data",
        "license": args.license or "see LICENSE files in this directory",
        "provenance": args.provenance or "Copied from upstream LanguageTool data",
        "files": files,
    }
    out = Path(args.output) if args.output else root / MANIFEST
    out.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{out}: {len(files)} files")
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    root = Path(args.data_dir)
    manifest_path = root / MANIFEST
    if not manifest_path.is_file():
        print(f"error: missing {manifest_path}", file=sys.stderr)
        return 1
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"error: cannot parse {manifest_path}: {exc}", file=sys.stderr)
        return 1
    files = manifest.get("files", {})
    errors = 0
    for rel, meta in sorted(files.items()):
        p = root / rel
        if not p.is_file():
            print(f"MISSING {rel}", file=sys.stderr)
            errors += 1
            continue
        if p.stat().st_size != meta.get("size"):
            print(f"SIZE MISMATCH {rel}", file=sys.stderr)
            errors += 1
            continue
        if sha256_file(p) != meta.get("sha256"):
            print(f"SHA256 MISMATCH {rel}", file=sys.stderr)
            errors += 1
    if errors:
        print(f"{root}: {errors} verification error(s)", file=sys.stderr)
        return 1
    print(f"{root}: {len(files)} files verified")
    return 0


def copy_file(src: Path, dst: Path, force: bool) -> str:
    if dst.exists() and not force:
        return "skipped"
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    return "copied"


def cmd_import(args: argparse.Namespace) -> int:
    lt_root = Path(args.lt_root)
    data_dir = Path(args.data_dir)
    lang = args.lang
    data_dir.mkdir(parents=True, exist_ok=True)
    sources: list[tuple[Path, Path]] = []
    rules_dir = lt_root / "org" / "languagetool" / "rules" / lang
    if rules_dir.is_dir():
        for p in sorted(rules_dir.iterdir()):
            if p.is_file() and p.suffix.lower() == ".xml":
                sources.append((p, data_dir / p.name))
    res_dir = lt_root / "org" / "languagetool" / "resource" / lang
    if res_dir.is_dir():
        for dirpath, dirnames, filenames in os.walk(res_dir):
            dirnames.sort()
            for name in sorted(filenames):
                p = Path(dirpath) / name
                if p.suffix.lower() in SKIP_IMPORT_SUFFIXES:
                    continue
                rel = p.relative_to(res_dir)
                sources.append((p, data_dir / rel))
    if not sources:
        print(f"error: no LanguageTool resources found for {lang!r} under {lt_root}", file=sys.stderr)
        return 1
    copied = skipped = 0
    for src, dst in sources:
        result = copy_file(src, dst, args.force)
        if result == "copied":
            copied += 1
        else:
            skipped += 1
    print(f"{lang}: copied {copied}, skipped {skipped} (use --force to overwrite)")
    if not args.no_manifest:
        ns = argparse.Namespace(
            data_dir=str(data_dir), language=lang,
            source=f"LanguageTool ({lt_root})", license="see LICENSE files in this directory",
            provenance="Imported with scripts/lt_data.py", output=None,
        )
        return cmd_manifest(ns)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("manifest")
    m.add_argument("data_dir")
    m.add_argument("--language")
    m.add_argument("--source")
    m.add_argument("--license")
    m.add_argument("--provenance")
    m.add_argument("--output")
    m.set_defaults(func=cmd_manifest)
    v = sub.add_parser("verify")
    v.add_argument("data_dir")
    v.set_defaults(func=cmd_verify)
    i = sub.add_parser("import")
    i.add_argument("--lang", required=True)
    i.add_argument("--lt-root", required=True)
    i.add_argument("--data-dir", required=True)
    i.add_argument("--force", action="store_true")
    i.add_argument("--no-manifest", action="store_true")
    i.set_defaults(func=cmd_import)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
