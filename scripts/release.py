#!/usr/bin/env python3
"""Ustawia wersję gry i przelicza sumy kontrolne.
Użycie: python3 scripts/release.py 1.1.1 "Krótki opis zmian"
Zmienia <meta name="wq-version"> w game/index.html i zapisuje game/version.json."""
import hashlib, json, re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent / "game"
ver = sys.argv[1]
note = sys.argv[2] if len(sys.argv) > 2 else ""
assert re.fullmatch(r"\d+\.\d+\.\d+", ver), "wersja w formacie X.Y.Z"
idx = root / "index.html"
html = idx.read_text(encoding="utf-8")
html, n = re.subn(r'<meta name="wq-version" content="[^"]*">', f'<meta name="wq-version" content="{ver}">', html)
assert n == 1, "brak meta wq-version w index.html"
idx.write_text(html, encoding="utf-8")
files = ["index.html", "peerjs.min.js", "icon.png"] + (["grafika.js"] if (root / "grafika.js").exists() else [])
if "grafika.js" in files and '"_2"' in (root / "grafika.js").read_text(encoding="utf-8")[:400]: files.append("grafika2.js") # druga część paczki teł
sha = {f: hashlib.sha256((root / f).read_bytes()).hexdigest() for f in files}
(root / "version.json").write_text(json.dumps({"version": ver, "note": note, "files": files, "sha256": sha}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("wersja", ver, sha)
