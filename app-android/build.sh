#!/bin/bash
# Buduje aplikację na Androida z paczek Ubuntu 24.04:
#   apt-get install --no-install-recommends aapt apksigner zipalign dalvik-exchange libandroid-23-java android-sdk-platform-23 android-framework-res
# Użycie: app-android/build.sh [katalog wynikowy]   Klucz podpisu: $WQ_KLUCZ (domyślnie /home/claude/klucz-android), NIE trzymamy go w repozytorium.
set -e
cd "$(dirname "$0")"; unset JAVA_TOOL_OPTIONS
WY=$(realpath -m "${1:-build}"); B=build; KL="${WQ_KLUCZ:-/home/claude/klucz-android}"
JAR=/usr/lib/android-sdk/platforms/android-23/android.jar
# Identyfikator aplikacji w telefonie. Od 1.3 inny niż pakiet kodu: stary klucz podpisu (17.12.2026) zaginął, a nowy identyfikator pozwala
# zainstalować nową aplikację obok starej (pl.wielkiquiz.gra) i przenieść statystyki synchronizacją. Nie zmieniać go już nigdy.
PAK="${WQ_PAKIET:-pl.wielkiquiz.quiz}"
rm -rf $B; mkdir -p $B/{gen,klasy,stub,assets/gra} "$WY"
cp ../game/{index.html,peerjs.min.js,icon.png,grafika.js,version.json} $B/assets/gra/
aapt package -f -m -J $B/gen -M AndroidManifest.xml -S res -I $JAR
javac -nowarn -source 8 -target 8 -encoding UTF-8 -bootclasspath $JAR -d $B/stub $(find stub -name '*.java') 2>&1 | grep -v 'warning' || true
javac -Xlint:-options -source 8 -target 8 -encoding UTF-8 -bootclasspath $JAR -cp $B/stub -d $B/klasy $(find src $B/gen -name '*.java')
dalvik-exchange --dex --min-sdk-version=24 --output=$B/classes.dex $B/klasy
aapt package -f -M AndroidManifest.xml --rename-manifest-package "$PAK" -S res -A $B/assets -I $JAR -0 arsc -F $B/gra.apk
python3 typ_uslugi.py $B/gra.apk
(cd $B && aapt add gra.apk classes.dex >/dev/null)
zipalign -f -p 4 $B/gra.apk $B/gra-a.apk
if [ ! -f "$KL/wielkiquiz.p12" ]; then
  mkdir -p "$KL"; chmod 700 "$KL"; head -c 24 /dev/urandom | base64 | tr -d '/+=' > "$KL/haslo.txt"
  keytool -genkeypair -keystore "$KL/wielkiquiz.p12" -storetype PKCS12 -storepass:file "$KL/haslo.txt" -alias gra -keyalg RSA -keysize 3072 -validity 14000 -dname "CN=Wielki Quiz"
fi
W=$(sed -n 's/.*versionName="\([^"]*\)".*/\1/p' AndroidManifest.xml)
apksigner sign --ks "$KL/wielkiquiz.p12" --ks-pass "file:$KL/haslo.txt" --ks-key-alias gra --min-sdk-version 24 --out "$WY/WielkiQuiz-$W.apk" $B/gra-a.apk
rm -f "$WY"/*.idsig; ls -la "$WY/WielkiQuiz-$W.apk"
