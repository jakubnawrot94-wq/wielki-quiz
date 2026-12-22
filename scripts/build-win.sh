#!/usr/bin/env bash
# Buduje instalator Windows (wymaga: node, wine64 do edycji ikony exe, NSIS z electron-builder).
set -euo pipefail
cd "$(dirname "$0")/../app"
rm -rf game && mkdir game && find ../game -maxdepth 1 -type f -exec cp {} game/ \;   # bez audio/ i plansze/ (gra pobiera je sama)
npm install --no-audit --no-fund
WINEDEBUG=-all npx electron-builder --win dir --x64
N=$(ls -d ~/.cache/electron-builder/nsis-3.0.4.1/nsis-* 2>/dev/null | head -1 || true)
if [ -z "$N" ]; then mkdir -p dist/nsis && curl -sSL https://github.com/electron-userland/electron-builder-binaries/releases/download/nsis-3.0.4.1/nsis-3.0.4.1.7z -o dist/nsis.7z && 7z x -y -odist/nsis dist/nsis.7z >/dev/null; N=$PWD/dist/nsis; fi   # wymaga p7zip-full
chmod +x "$N/linux/makensis"
NSISDIR=$N "$N/linux/makensis" -V2 -INPUTCHARSET UTF8 installer.nsi
ls -la dist/*.exe
