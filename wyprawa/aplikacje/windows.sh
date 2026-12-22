#!/usr/bin/env bash
# Instalator „Wyprawa przez Śródziemie” na Windows: ten sam program co app/ (Electron), z inną nazwą, ikoną i adresem aktualizacji.
# Użycie: wyprawa/aplikacje/windows.sh <katalog roboczy> <katalog wynikowy>   (potrzebne: node, wine64, p7zip-full; resztę pobiera npm)
set -euo pipefail
WER=1.0.0
R=$(cd "$(dirname "$0")/../.." && pwd); T=$(realpath -m "$1"); WY=$(realpath -m "$2"); mkdir -p "$T/build" "$WY"; cd "$T"; rm -rf game dist; mkdir game; cp "$R"/wyprawa/gra/* game/; cp "$R"/wyprawa/ikona/icon.{png,ico} build/
sed "s#wielki-quiz/main/game/#wielki-quiz/main/wyprawa/gra/#;s#title: 'Wielki Quiz'#title: 'Wyprawa przez Śródziemie'#;s/#2a1a0c/#1a110a/g;s#^// Wielki Quiz#// Wyprawa przez Śródziemie#" "$R/app/main.js" > main.js; grep -q 'main/wyprawa/gra/' main.js; ! grep -n 'Wielki Quiz' main.js
node -e 'const p=require(process.argv[1]);p.name="wyprawa-srodziemie";p.productName="Wyprawa";p.version=process.argv[2];p.description="Wyprawa przez Śródziemie: quiz o świecie Tolkiena";p.build.appId="pl.nowe-ksztalty.wyprawa";p.build.productName="Wyprawa";require("fs").writeFileSync("package.json",JSON.stringify(p,null,2))' "$R/app/package.json" $WER
sed "s#!define APP \"Wielki Quiz\"#!define APP \"Wyprawa przez Śródziemie\"#;s#!define VER \"[0-9.]*\"#!define VER \"$WER\"#;s#Uninstall\\\\WielkiQuiz#Uninstall\\\\WyprawaSrodziemie#;s#WielkiQuiz-Instalator#Wyprawa-Instalator#;s#Programs\\\\\${APP}\"#Programs\\\\Wyprawa\"#;s#VIProductVersion \"[0-9.]*\"#VIProductVersion \"$WER.0\"#;s#INSTDIR\\\\\${APP}.exe#INSTDIR\\\\Wyprawa.exe#g;s#Gra planszowa z 20 000 pytań dla 1–6 graczy. Można grać na jednym komputerze albo przez internet ze znajomymi.#Quiz o świecie Tolkiena: 9 etapów z Shire do Mordoru i 1000 pytań.#" "$R/app/installer.nsi" > installer.nsi
! grep -n 'WielkiQuiz\|Wielki Quiz\|20 000\|INSTDIR.\${APP}' installer.nsi
[ -d node_modules/electron-builder ] || npm install --no-audit --no-fund
WINEDEBUG=-all npx electron-builder --win dir --x64
N=$(ls -d ~/.cache/electron-builder/nsis-3.0.4.1/nsis-* 2>/dev/null | head -1 || true)
if [ -z "$N" ]; then mkdir -p nsis && curl -sSL https://github.com/electron-userland/electron-builder-binaries/releases/download/nsis-3.0.4.1/nsis-3.0.4.1.7z -o nsis.7z && 7z x -y -onsis nsis.7z >/dev/null; N=$T/nsis; fi
chmod +x "$N/linux/makensis"; NSISDIR=$N "$N/linux/makensis" -V2 -INPUTCHARSET UTF8 installer.nsi
cp dist/Wyprawa-Instalator-$WER.exe "$WY/"; ls -la "$WY"
