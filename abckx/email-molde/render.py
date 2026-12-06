#!/usr/bin/env python3
"""Expand one HTML/TXT molde into Authelia's six standalone override files.

Offline deployment helper. Never sends mail or changes a running service.
"""
import argparse
import html
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
KINDS = ("Event", "IdentityVerificationJWT", "IdentityVerificationOTC")


def validate(brand):
    expected = {"product_name", "primary_color", "logo_url", "footer_url"}
    if set(brand) != expected or not all(isinstance(v, str) for v in brand.values()):
        raise ValueError("brand needs exactly four string tokens: " + ", ".join(sorted(expected)))
    for value in brand.values():
        if "{{" in value or "@@" in value or any(ord(c) < 32 or ord(c) == 127 for c in value):
            raise ValueError("tokens must not contain template syntax or control characters")
    if not brand["product_name"].strip():
        raise ValueError("product_name must not be empty")
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", brand["primary_color"]):
        raise ValueError("primary_color must be #RRGGBB")
    for key in ("logo_url", "footer_url"):
        if key == "logo_url" and not brand[key]:
            continue
        url = urlsplit(brand[key])
        if url.scheme != "https" or not url.hostname or url.username or url.password or any(c.isspace() for c in brand[key]):
            raise ValueError(key + " must be absolute HTTPS without credentials or whitespace")


def render(brand, output):
    validate(brand)
    rendered = {}
    for ext in ("html", "txt"):
        base = (ROOT / ("base." + ext)).read_text(encoding="utf-8")
        tokens = {key.upper(): html.escape(value, quote=True) if ext == "html" else value
                  for key, value in brand.items()}
        tokens["LOGO"] = ('<img src="' + tokens["LOGO_URL"] + '" alt="' + tokens["PRODUCT_NAME"]
                          + '" width="44" height="44" style="vertical-align:middle" />') if brand["logo_url"] and ext == "html" else ""
        for kind in KINDS:
            values = tokens | {"KIND": kind}
            text = re.sub(r"@@([A-Z_]+)@@", lambda m: values[m[1]], base)
            if "@@" in text:
                raise ValueError("unresolved molde token")
            rendered[kind + "." + ext] = text.replace("\n", "\r\n").encode("utf-8")
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)
    for name, data in rendered.items():
        (output / name).write_bytes(data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--brand", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True, help="new directory; existing paths are never overwritten")
    args = parser.parse_args()
    try:
        render(json.loads(args.brand.read_text(encoding="utf-8")), args.output)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"molde: {error}\n")
    print(f"Generated six notification overrides in {args.output}")
