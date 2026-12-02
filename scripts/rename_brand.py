#!/usr/bin/env python3
from pathlib import Path
import re, sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else "decoded")
extensions = {".smali", ".xml", ".json", ".txt", ".properties", ".yml", ".yaml", ".cfg", ".ini", ".html", ".js", ".css"}
changed = 0

def replace(data: bytes) -> bytes:
    data = re.sub(rb"upgiwgram", b"VizloreGram", data, flags=re.I)
    data = re.sub(rb"upgiw", b"Vizlore", data, flags=re.I)
    return data

for p in root.rglob("*"):
    if p.is_file() and (p.suffix.lower() in extensions or p.name == "AndroidManifest.xml"):
        try:
            old = p.read_bytes()
            new = replace(old)
            if p.name == "strings.xml":
                s = new.decode("utf-8")
                s = re.sub(r'(<string\\s+name="AppName">).*?(</string>)', r'\\1VizloreGram\\2', s)
                new = s.encode()
            if old != new:
                p.write_bytes(new)
                changed += 1
        except (UnicodeDecodeError, OSError):
            pass

# Rename path components that contain the old brand, deepest first.
for p in sorted(root.rglob("*"), key=lambda x: len(x.parts), reverse=True):
    new_name = re.sub(r"upgiwgram", "VizloreGram", p.name, flags=re.I)
    new_name = re.sub(r"upgiw", "Vizlore", new_name, flags=re.I)
    if new_name != p.name:
        target = p.with_name(new_name)
        if not target.exists():
            p.rename(target)

print(f"Updated branding in {changed} text files.")
