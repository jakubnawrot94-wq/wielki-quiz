#!/bin/bash
# Aplikacja „Wyprawa przez Śródziemie” na Androida: ten sam kod co app-android/, z inną nazwą, pakietem (pl.wielkiquiz.wyprawa), ikoną i adresem aktualizacji.
# Użycie: wyprawa/aplikacje/android.sh <katalog wynikowy>   (najpierw test na atrapie Androida, potem budowanie; paczki jak w app-android/build.sh)
# Nowy APK jest potrzebny tylko po zmianach w app-android/: podbij NR i WER. Zmiany gry aplikacja pobiera sama z wyprawa/gra/version.json.
set -e -o pipefail
NR=1; WER=1.0
R=$(cd "$(dirname "$0")/../.." && pwd); WY=$(realpath -m "${1:-.}"); T=$(mktemp -d); mkdir -p "$T/game" "$WY"
cp "$R"/wyprawa/gra/* "$T/game/"; cp -r "$R/app-android" "$T/"; cd "$T/app-android"; rm -rf build; cp -r "$R/wyprawa/ikona/res/." res/
for k in src test; do mv $k/pl/wielkiquiz/gra $k/pl/wielkiquiz/wyprawa; done
grep -rlZ 'pl.wielkiquiz.gra\|pl/wielkiquiz/gra' . | xargs -0 sed -i 's#pl\.wielkiquiz\.gra#pl.wielkiquiz.wyprawa#g;s#pl/wielkiquiz/gra#pl/wielkiquiz/wyprawa#g'
J=src/pl/wielkiquiz/wyprawa
sed -i "s#main/game/#main/wyprawa/gra/#;s#WERSJA = \"[0-9.]*\"#WERSJA = \"$WER\"#;s#0xff2a1a0c#0xff1a110a#;s#\"Wielki Quiz \"#\"Wyprawa przez Śródziemie \"#" $J/Gra.java; sed -i 's#WielkiQuiz:muzyka#Wyprawa:muzyka#' $J/Usluga.java
sed -i "s#versionCode=\"[0-9]*\"#versionCode=\"$NR\"#;s#versionName=\"[0-9.]*\"#versionName=\"$WER\"#" AndroidManifest.xml; sed -i 's#Wielki Quiz#Wyprawa przez Śródziemie#;s/#2a1a0c/#1a110a/' res/values/wartosci.xml
# Wyprawa nie ma gry online, więc nie prosi o mikrofon
sed -i '/rozmowa głosowa w grze online: początek/,/rozmowa: koniec/d;s/ android:maxLines="130"/ android:maxLines="2"/' AndroidManifest.xml
sed -i 's#,peerjs.min.js##' build.sh test.sh; sed -i 's#WielkiQuiz-\$W#Wyprawa-$W#g' build.sh; sed -i 's#"version": "3.1.0"#"version": "0.0.1"#' test.sh; sed -i 's#"peerjs.min.js", ##;s#> 2000000#> 500000#' test/pl/wielkiquiz/wyprawa/Proba.java
grep -q 'main/wyprawa/gra/' $J/Gra.java && ! grep -rn 'main/game/\|Wielki Quiz"' src res AndroidManifest.xml
bash test.sh | tee "$T/test.txt"; ! grep -q 'ŹLE\|AWARIA' "$T/test.txt"
WQ_PAKIET=pl.wielkiquiz.podroz bash build.sh "$WY"; rm -rf "$T"   # inny identyfikator niż w 1.0, bo jest podpisana nowym kluczem (22.12.2026)
