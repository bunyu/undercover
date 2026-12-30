# Odd Echo
Pass one phone around for 3–12 players. Tap How to play for rules. Android 8+ with updated Android System WebView. Games are held in memory only.

## Build
Use Linux, Java 21, zip and Android build tools 34. Set BUILD_TOOLS to the extracted build-tools directory, ECJ to Eclipse compiler 3.38.0 jar and ANDROID_JAR to the Android platform jar (built with com.google.android:android:4.1.1.4). Export KEYSTORE pointing to your own signing keystore and STOREPASS containing its password. Use the same key and store password. Run bash build.sh. A different signing key requires uninstalling the previous build.

## Test
Open assets/index.html in a modern browser or run python test.py with Playwright and /usr/bin/chromium installed.
