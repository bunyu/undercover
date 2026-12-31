# Odd Echo

**[Download Odd Echo v1.5 for Android](https://github.com/bunyu/undercover/raw/main/OddEcho.apk)** · [View APK on GitHub](./OddEcho.apk)

Play offline with 3–12 friends on one phone. French is the default language. You can switch to Vietnamese or English on the setup screen. Only your language preference is saved.

## Install or update

1. Download `OddEcho.apk` on a phone running Android 8 or later with an up-to-date Android System WebView.
2. Open the download. If Android asks, allow your browser or file manager to install this app.
3. Tap **Install** or **Update**. You can turn off the installation permission afterward.

On the setup screen, press Android Back to exit. From rules or results, Back returns to setup. During a game, Back hides private information and asks whether to end the game. Press Back again to dismiss the prompt.

Version 1.3 introduced extra space below the controls for Android navigation buttons. It includes 18 themes with 540 pairs and 1,080 distinct words and phrases per language.

## How to play

1. Choose the player count, roles, difficulty and theme. Names are optional.
2. Pass the phone around. Each player can edit their name before revealing their card. The new name appears in voting, results and replays. Each player views their card privately and hides it before passing the phone on.
3. Give one clue each without saying your word. Discuss and vote aloud.
4. Select the voted player's name and confirm. If the vote is tied, choose **Tie** for another clue round.

Easy, Normal and Complex each have 180 pairs, ten per theme. The suggested roles reset when the player count changes. Choose a fixed count (including zero) or **Random** independently for Undercover and White Hats. Keep at least one civilian and at least one special role. Random picks uniformly from the valid combinations on each deal, including replays. The displayed civilian range reflects the possible outcomes. Use Recommended to restore the suggested counts.

| Players | Undercover | White Hats |
| --- | --- | --- |
| 3–4 | 1 | 0 |
| 5–6 | 1 | 1 |
| 7–10 | 2 | 1 |
| 11 | 2 | 2 |
| 12 | 3 | 2 |

Civilians share one word and all Undercover players share the other. White Hats get no word and never start the first clue round. A voted-out White Hat gets one guess at the civilian word before checking any other win condition. A correct answer wins immediately for that player alone. Matching ignores capitalization, spacing, accents, hyphens and apostrophes. It accepts common English and French plural forms and Vietnamese plural markers.

Civilians win when all special roles are out. Undercover wins when they reach half the remaining players. If they already start at half or more, they must eliminate all other roles to win. If only White Hats remain, they win together.

## Build
Use Linux, Java 21, zip and Android build tools 34. Set BUILD_TOOLS to the extracted build-tools directory, ECJ to Eclipse compiler 3.38.0 jar and ANDROID_JAR to the Android SDK platform 35 android.jar. Export KEYSTORE pointing to your own signing keystore and STOREPASS containing its password. Use the same key and store password. Run bash build.sh. A different signing key requires uninstalling the previous build.

## Test
Open assets/index.html in a modern browser or run python test.py after building the APK with Playwright installed and /usr/bin/chromium installed.
