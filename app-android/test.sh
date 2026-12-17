#!/bin/bash
# Uruchamia prawdziwy kod aplikacji (src/) na atrapie Androida. Użycie: app-android/test.sh ; wymaga tylko JDK. Puść przed każdym nowym APK.
set -e
cd "$(dirname "$0")"; unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS; B=$(mktemp -d); export LC_ALL=C.UTF-8
mkdir -p $B/{k,r/pl/wielkiquiz/gra,zas/gra,dane}; cp ../game/{index.html,peerjs.min.js,icon.png,grafika.js,version.json} $B/zas/gra/
echo 'package pl.wielkiquiz.gra; final class R{ static final class drawable{static final int ic_powiadomienie=1;} }' > $B/r/pl/wielkiquiz/gra/R.java
javac -nowarn -Xlint:none -encoding UTF-8 -d $B/k $(find test src $B/r -name '*.java') 2>&1 | grep -v '^Note' || true
P=(); [ -n "$HTTPS_PROXY" ] && P=(-Djavax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts -Djavax.net.ssl.trustStoreType=JKS -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=$(echo $HTTPS_PROXY | grep -o '[0-9]*$'))
W=0
echo; java "${P[@]}" -cp $B/k pl.wielkiquiz.gra.Proba $B/zas $B/dane "jest (GitHub)" || W=1
rm -rf $B/dane/*; echo; java -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=1 -cp $B/k pl.wielkiquiz.gra.Proba $B/zas $B/dane "brak internetu" || W=1
rm -rf $B/dane/*; sed -i 's/"version": "[0-9.]*"/"version": "3.1.0"/;s/\("index.html": "\)[0-9a-f]*/\10000000000000000000000000000000000000000000000000000000000000000/' $B/zas/gra/version.json
echo; java "${P[@]}" -cp $B/k pl.wielkiquiz.gra.Proba $B/zas $B/dane "jest, czeka nowa wersja" || W=1
rm -rf $B; exit $W
