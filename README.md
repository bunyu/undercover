# Odd Echo

**[Download Odd Echo v1.9 for Android](https://github.com/bunyu/undercover/raw/main/OddEcho.apk)** · [View APK on GitHub](./OddEcho.apk)

Play offline with 3–12 friends on one phone. French is the default language. You can switch to Vietnamese or English on the setup screen. Language, player names, player count and scores are stored locally on the phone.

## Install or update

1. Download `OddEcho.apk` on a phone running Android 8 or later with an up-to-date Android System WebView.
2. Open the download. If Android asks, allow your browser or file manager to install this app.
3. Tap **Install** or **Update**. You can turn off the installation permission afterward.

On the setup screen, press Android Back to exit. From rules or results, Back returns to setup. During a game, Back hides private information and asks whether to end the game. Press Back again to dismiss the prompt.

Version 1.7 includes 39 themes and 2,533 pairs in each language. The 5,066 distinct answers include the original 1,080 entries, 566 country, region and discovery terms, and 3,420 short phrases built from translated patterns. Select one of the first 18 themes for the original vocabulary. The new phrase themes start at Market day.

## How to play

1. Choose the player count, roles, difficulty and theme. Names are optional.
2. Pass the phone around. Each player can edit their name before revealing their card. The new name appears in voting, results and replays. Each player views their card privately and hides it before passing the phone on.
3. Follow the numbered list. Each new game shuffles the handoff and speaking order. Mr White never starts the first clue round. Give one clue each without saying your word. Discuss and vote aloud.
4. Select the voted player's name and confirm. If the vote is tied, choose **Tie** for another clue round.

## Difficulty

Easy starts with 196 familiar pairs that children can describe without specialized knowledge. Normal has 664 pairs including similar concepts and short phrases. Complex has 1,673 pairs including specialized vocabulary and longer phrases. The theme menu shows available themes and pair counts for the selected level.

After playing, use the results screen to choose the level that best fits your group for that pair. Think about whether everyone understood both answers and could find several clues without giving the word away. The choice is saved on this device for that language. Select Suggested level to restore the default for that pair.

## Team selection

The suggested roles reset when the player count changes. Set the **Undercover total** first, then choose how many of those players are Mr White. For example, with 7 players, 3 Undercover including 1 Mr White gives 4 civilians, 2 infiltrators with a shared word and 1 Mr White without a word. Either setting can be Random. Each deal picks a valid combination with a strict civilian majority. Mr White counts once inside the Undercover total. The maximum team size is half the player count rounded down for odd counts, or one less than half for even counts.

| Players | Undercover total | Including Mr White |
| --- | --- | --- |
| 3–4 | 1 | 0 |
| 5–6 | 2 | 1 |
| 7–10 | 3 | 1 |
| 11 | 4 | 2 |
| 12 | 5 | 2 |

Civilians win by eliminating the entire Undercover team. The Undercover team wins only when exactly one civilian remains. Play continues at equal team sizes or even if civilians are outnumbered while two or more remain.

A voted-out Mr White has one immediate guess at the civilian word before any other win condition is checked. A correct answer is a solo win worth 3 points for that player only. A wrong answer eliminates that player and the normal win conditions apply.

## Party standings

Everyone on the winning team scores, including eliminated players. Each winning Mr White earns 3 points and every other winning player earns 1. Losing players earn zero. Ending a game early leaves scores unchanged.

The results show points earned and cumulative standings. Scores follow player positions, even when a name changes. Shuffling the turn order leaves player scores in their original slots. Before starting a new party, open **Party standings** on the setup screen, select **Reset scores** and confirm. This keeps names and clears all scores.

## Build
Use Linux, Java 21, zip and Android build tools 34. Set BUILD_TOOLS to the extracted build-tools directory, ECJ to Eclipse compiler 3.38.0 jar and ANDROID_JAR to the Android SDK platform 35 android.jar. Export KEYSTORE pointing to your own signing keystore and STOREPASS containing its password. Use the same key and store password. Run bash build.sh. A different signing key requires uninstalling the previous build.

## Test
Open assets/index.html in a modern browser or run python test.py after building the APK with Playwright installed and /usr/bin/chromium installed.

## Vocabulary credits

Country, region and discovery names are adapted from [Unicode CLDR 47](https://cldr.unicode.org/), using the French, Vietnamese and English territory names and emoji annotations. The [Unicode License v3](assets/UNICODE-LICENSE.txt) is included in the APK. All vocabulary works offline.
