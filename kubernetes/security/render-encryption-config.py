"""Render a fresh configuration for a NEW cluster, without printing the key."""

import base64
import os
from pathlib import Path
import secrets
import sys

if len(sys.argv) != 2:
    raise SystemExit("Usage: python3 render-encryption-config.py /private/path/config.yaml")

target = Path(sys.argv[1]).resolve()
if target.is_relative_to(Path(__file__).resolve().parents[2]):
    raise SystemExit("Choose a file outside this repository.")
template = Path(__file__).with_name("encryption-config.yaml").read_text(encoding="utf-8")
marker = "__GENERATE_FOR_CLUSTER__"
if template.count(marker) != 1:
    raise SystemExit("Unexpected template format.")
key = base64.b64encode(secrets.token_bytes(32)).decode("ascii")
with os.fdopen(os.open(target, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w") as out:
    out.write(template.replace(marker, key))
