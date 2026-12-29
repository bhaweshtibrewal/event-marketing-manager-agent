#!/usr/bin/env python3
"""Short-link registry for printed QR codes. A slug is never handed out twice. Standard library only.

  qr_registry.py mint REGISTRY.json BASE TARGET_URL PLACEMENT [--exists]   prints the new slug
  qr_registry.py retire REGISTRY.json SLUG
  qr_registry.py retarget REGISTRY.json SLUG NEW_TARGET_URL
  qr_registry.py export REGISTRY.json                                      CSV of every slug

--exists must be passed to confirm the target page is live. Minting without it is refused.
"""
import csv
import json
import pathlib
import re
import sys

SLUG = re.compile(r"[^a-z0-9]+")


def load(path):
    p = pathlib.Path(path)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {"slugs": {}}


def save(path, reg):
    pathlib.Path(path).write_text(json.dumps(reg, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def check_url(url):
    if not url.startswith("https://"):
        raise ValueError("target must be an absolute https link")


def mint(reg, base, target, placement, exists=False):
    if not exists:
        raise ValueError("confirm the target page is live first (--exists)")
    check_url(target)
    root = SLUG.sub("-", base.lower()).strip("-") or "link"
    slug, n = root, 1
    while slug in reg["slugs"]:          # retired slugs stay in the registry, so they are never reused
        n += 1
        slug = f"{root}-{n}"
    reg["slugs"][slug] = {"target": target, "placement": placement, "status": "live"}
    return slug


def retire(reg, slug):
    reg["slugs"][slug]["status"] = "retired"


def retarget(reg, slug, target):
    check_url(target)
    if reg["slugs"][slug]["status"] != "live":
        raise ValueError("cannot retarget a retired slug")
    reg["slugs"][slug]["target"] = target


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd, path = argv[0], argv[1]
    reg = load(path)
    try:
        if cmd == "mint" and len(argv) >= 5:
            print(mint(reg, argv[2], argv[3], argv[4], "--exists" in argv))
        elif cmd == "retire" and len(argv) == 3:
            retire(reg, argv[2])
        elif cmd == "retarget" and len(argv) == 4:
            retarget(reg, argv[2], argv[3])
        elif cmd == "export":
            w = csv.writer(sys.stdout)
            w.writerow(["slug", "placement", "target", "status"])
            for s, v in sorted(reg["slugs"].items()):
                w.writerow([s, v["placement"], v["target"], v["status"]])
            return 0
        else:
            print(__doc__)
            return 2
    except (ValueError, KeyError) as e:
        print(f"qr_registry: {e}", file=sys.stderr)
        return 1
    save(path, reg)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
