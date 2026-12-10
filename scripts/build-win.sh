#!/usr/bin/env bash
# Buduje instalator Windows (wymaga: node, wine64 do edycji ikony exe, NSIS z electron-builder).
set -euo pipefail
cd "$(dirname "$0")/../app"
rm -rf game && mkdir game && cp ../game/* game/
npm install --no-audit --no-fund
WINEDEBUG=-all npx electron-builder --win dir --x64
N=$(ls -d ~/.cache/electron-builder/nsis-3.0.4.1/nsis-* | head -1)
NSISDIR=$N "$N/linux/makensis" -V2 installer.nsi
ls -la dist/*.exe
