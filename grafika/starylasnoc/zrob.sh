#!/bin/bash
# „Stary Las nocą”: złożenie wszystkiego od zera. Użycie: grafika/starylasnoc/zrob.sh <katalog roboczy>
# Potrzebne: numpy, scipy, opencv-contrib-python-headless, pillow, onnxruntime oraz model głębi MiDaS v2.1 small
# (plik model-f6b98070.onnx z wydania v2_1 repozytorium isl-org/MiDaS) w katalogu roboczym.
set -e
S=$(cd "$(dirname "$0")" && pwd); R=$(cd "$S/../.." && pwd); mkdir -p "$1/war" "$1/zyc"; W=$(cd "$1" && pwd); cd "$W"
[ -f gleb.npy ] || python3 "$S/gleb.py"          # głębia obrazu dziennego
[ -f alfy.npz ] || python3 "$S/wytnij.py"        # dąb i wierzba wycięte z obrazu
python3 "$S/atlas.py"; python3 "$S/maski.py"     # nocny las z prześwitami, gałęzie, kości; niebo i dno; maska wody
cp kraj-starylasnoc.webp war/; cp noc-tlo.png war/noc-starylasnoc.png; cp las.json "$R/grafika/wbudowane/las-starylasnoc.json"
cd "$R"; python3 grafika/wstaw.py --warstwy "$W/war" --maski "$W/mas"; python3 grafika/zycie.py "$W/zyc" starylasnoc; python3 grafika/wstaw.py --zyc "$W/zyc"
echo "Na koniec: nieruchomy obraz ren/starylasnoc.png = zrzut z samej gry (1600x900, bez interfejsu) i wstaw.py --ren <ren>."
