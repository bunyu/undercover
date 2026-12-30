#!/bin/bash
set -eu
export PATH="$BUILD_TOOLS:$PATH"
mkdir -p out
java -jar "$ECJ" -1.8 -proc:none -cp "$ANDROID_JAR" -d out Main.java
d8 --min-api 26 --output out out/party/echo/local/Main.class
aapt package -f -M AndroidManifest.xml -S res -A assets -I "$ANDROID_JAR" -F out/raw.apk
(cd out && zip -q raw.apk classes.dex)
zipalign -f 4 out/raw.apk out/aligned.apk
apksigner sign --ks "$KEYSTORE" --ks-pass env:STOREPASS --out OddEcho.apk out/aligned.apk
apksigner verify --verbose OddEcho.apk
