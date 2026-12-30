# Odd Echo

[Download Odd Echo v1.3 for Android 8+](https://github.com/bunyu/undercover/raw/main/OddEcho.apk)
Pass one phone around for 3–12 players. French is the default. Choose Vietnamese or English on the setup screen. Only language preference is saved. The 18 themes contain 540 pairs and 1,080 distinct words and phrases per language. Vote aloud and select one remaining player, or choose a tie. Android 8+ with updated Android System WebView. Games are held in memory only.

## Build
Use Linux, Java 21, zip and Android build tools 34. Set BUILD_TOOLS to the extracted build-tools directory, ECJ to Eclipse compiler 3.38.0 jar and ANDROID_JAR to the Android platform jar (built with com.google.android:android:4.1.1.4). Export KEYSTORE pointing to your own signing keystore and STOREPASS containing its password. Use the same key and store password. Run bash build.sh. A different signing key requires uninstalling the previous build.

## Test
Open assets/index.html in a modern browser or run python test.py after building the APK with Playwright installed and /usr/bin/chromium installed.

## Playing version 1.3

Easy, Normal and Complex each have 180 pairs, ten per theme. The suggested roles reset when the player count changes. Adjust either count before dealing while keeping a civilian majority. With three or four players the single special slot can switch roles.

| Players | Undercover | White Hats |
| --- | --- | --- |
| 3–4 | 1 | 0 |
| 5–6 | 1 | 1 |
| 7–10 | 2 | 1 |
| 11 | 2 | 2 |
| 12 | 3 | 2 |

Civilians share one word and all Undercover players share the other. White Hats get no word and never start the first clue round. A voted-out White Hat gets one guess at the civilian word before checking any other win condition. A correct answer wins immediately for that player alone. Matching ignores capitalization, spacing, accents, hyphens and apostrophes. It accepts common English and French plural forms and Vietnamese plural markers.

Civilians win when all special roles are out. Undercover wins when they make up at least half the remaining players. If only White Hats remain, they win together.
