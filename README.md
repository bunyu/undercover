# Odd Echo

[Download Odd Echo v1.1 for Android 8+](https://github.com/bunyu/undercover/raw/main/OddEcho.apk)
Pass one phone around for 3–12 players. French is the default. Choose Vietnamese or English on the setup screen. Only language preference is saved. The six packs contain 120 pairs per language. Vote aloud and select one remaining player, or choose a tie. Android 8+ with updated Android System WebView. Games are held in memory only.

## Build
Use Linux, Java 21, zip and Android build tools 34. Set BUILD_TOOLS to the extracted build-tools directory, ECJ to Eclipse compiler 3.38.0 jar and ANDROID_JAR to the Android platform jar (built with com.google.android:android:4.1.1.4). Export KEYSTORE pointing to your own signing keystore and STOREPASS containing its password. Use the same key and store password. Run bash build.sh. A different signing key requires uninstalling the previous build.

## Test
Open assets/index.html in a modern browser or run python test.py after building the APK with Playwright installed and /usr/bin/chromium installed.
