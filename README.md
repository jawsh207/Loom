# Loom

A home-screen launcher for GrapheneOS, built from GrapheneOS's Launcher3 (Android 17). It has no Google services and no search bar.

A loom weaves separate threads into a single fabric; Loom weaves folder covers, drawer tabs, colorful icons, a feed reader and more into one cohesive home screen.

Loom was called Folio before version 0.3. Its package name is still `app.folio.launcher`, so it updates over Folio in place and keeps your home screen and settings.

What Loom adds (for a plain-language tour of how it all works, see [docs/HOW-IT-WORKS.md](docs/HOW-IT-WORKS.md)):
- **Drawer tabs**: create tabs for the app drawer and choose their apps, from the drawer or from Loom's settings. Swipe left or right to move between tabs. Apps in a tab are shown only there, not under the main **Apps** tab.
- **Rename and hide apps**: long-press an app to give it a name of your own (drawer, home screen and search), or to hide it from the app drawer. Type **hidden** in the drawer's search to find hidden apps and unhide them.
- **Double-tap to lock**: double-tap an empty part of the home screen to turn the screen off.
- **Swipe down for notifications**: swipe down anywhere on the home screen to open the notification shade. This and double-tap to lock can be turned off in **Home settings › Gestures**.
- **Cover folders**: the folder shows its first app's icon; a tap opens that app, and a swipe up opens the folder. Turn it on from the folder's ⋮ menu, which also has **Rename folder**.
- **Colorful GrapheneOS icons** (always on): GrapheneOS's apps show their symbol in white on a color of their own instead of black on white, and Brave shows its lion in white on orange.
- **Grid sizes**: in **Home settings › Grid**, choose the home screen's columns (3–8) and rows (3–10), how many icons the dock holds, and the app drawer's columns, with a live preview. Changing the home screen or dock size keeps everything: items stay where they are when they fit, anything that doesn't moves to the nearest free spot or a new page, dock icons that don't fit the dock move to the home screen, and widgets bigger than the grid shrink to fit. Icons shrink when there are more columns than the phone's default.
- **Backup & restore**: in **Home settings › Backup & restore**, save your home screen and dock (pages, folders, widgets, shortcuts), Loom's settings, drawer tabs, renamed and hidden apps, and feeds to a `.zip` file, and bring them back later or on another phone. On a new phone, widgets need a tap to set up again.
- **Show long app names** and **Landscape mode**: two of Launcher3's own settings, offered in **Home settings**. Long app names take two lines in the drawer and search (English only); Landscape mode keeps the home screen sideways on phones.
- **Allow home screen rotation** (off by default): lets the home screen and Loom's settings turn with the phone when auto-rotate is on.
- **Lock home screen**: at the bottom of **Home settings**, stops shortcuts, folders and widgets on the home screen and dock from being moved, removed, resized or added (including new apps and "add to home screen" requests). Apps still open and their long-press menus still work; touch and hold an empty spot to unlock the home screen. It stays unlocked until you choose **Lock desktop** from an empty spot's menu, leave Loom for another app, or turn the screen off.
- **Feed panel** (off by default): swipe right from the first home screen page to read RSS, Atom and JSON feeds in a Material 3 panel. Opening an article shows just the article (text, images, headings, quotes and links), pulled from its page the way Firefox's Reader View does, instead of loading the whole website. Add a feed or just a site's address, import or export OPML, sort feeds into folders, and star articles. Article text can be selected and copied. **Share** sends an article's link (pick a browser there to open it in one), and **Listen** reads it out loud with the phone's text-to-speech engine. The story style (compact or large images) and text size are in **Manage feeds › Style**. **Manage feeds › At the top** can put a **Coming up** card (the date, your next alarm and your next 4 calendar events in the coming 7 days) and one widget of your choice above the stories (drag the handle under it to resize it; **Widget first** puts it above Coming up). New articles are checked in the background, from every hour to once a day (or only when you refresh), optionally only on Wi-Fi. Turn it on in **Home settings › Feeds**; Loom only uses the network for this, and only while it's on.
- **Easy to switch to**: Loom appears in other launchers' app drawers. Opening it asks to make Loom your default home app.


## Screenshots

<img src="fastlane/metadata/android/en-US/images/phoneScreenshots/1.png" width="200" alt="Home screen with widgets and the dock"> <img src="fastlane/metadata/android/en-US/images/phoneScreenshots/2.png" width="200" alt="App drawer with tabs"> <img src="fastlane/metadata/android/en-US/images/phoneScreenshots/3.png" width="200" alt="Feed panel with the weather, what's coming up and articles">

<img src="fastlane/metadata/android/en-US/images/phoneScreenshots/4.png" width="200" alt="Reading an article in the feed panel"> <img src="fastlane/metadata/android/en-US/images/phoneScreenshots/5.png" width="200" alt="Home settings"> <img src="fastlane/metadata/android/en-US/images/phoneScreenshots/6.png" width="200" alt="Grid sizes with a live preview">

<img src="fastlane/metadata/android/en-US/images/phoneScreenshots/7.png" width="200" alt="Feed settings">

Taken on a GrapheneOS phone.

## Download

Open **Releases** and download the APK from the newest release.

Releases are only published when you ask for one: go to **Actions › Build release › Run workflow**, pick the branch (normally `main`), optionally type a version such as `1.0`, and press **Run workflow**. Leave the version blank to add one to the newest release's last number (0.6.2 → 0.6.3); type one such as `0.7.0` to start a new series. Pushing a `v*` tag (for example `v1.0`) also publishes a release. Each release page starts with a recap of what changed, taken from the **Unreleased** section of [CHANGELOG.md](CHANGELOG.md), which is then filed under the new version number. If that section is empty, the recap lists the commits since the previous release.

Ordinary pushes still build the APK on **Actions › Build Loom**, to check the code compiles. That APK is kept as the run's **Loom** artifact but isn't published.

Loom is built for GrapheneOS's Android 17 and is also tested on Android 16. It needs Android 16 or later.

### Installing on GrapheneOS
1. Install the APK and open Loom from your current launcher, which asks to make it your home app. You can also pick it in **Settings › Apps › Default apps › Home app**. The GrapheneOS launcher stays installed, so you can switch back.
2. Double-tap to lock (and the most reliable swipe-down for notifications) uses an accessibility service. If **Loom screen lock** is greyed out in Accessibility settings, first go to **Settings › Apps › Loom › ⋮ › Allow restricted settings**.

### Signing
Without a key, CI signs the APK with a throwaway debug key that changes every run, so each new build has to be uninstalled and reinstalled. For updates that install over the previous version, add your own key as repository secrets:

```bash
keytool -genkeypair -v -keystore folio.jks -alias folio -keyalg RSA -keysize 4096 -validity 10000
base64 -w0 folio.jks   # paste the output into the FOLIO_KEYSTORE_BASE64 secret
```

Add these under **Settings › Secrets and variables › Actions**:

| Secret | Value |
|---|---|
| `FOLIO_KEYSTORE_BASE64` | the base64 text above |
| `FOLIO_KEYSTORE_PASSWORD` | keystore password |
| `FOLIO_KEY_ALIAS` | `folio` |
| `FOLIO_KEY_PASSWORD` | key password |

Keep `folio.jks` somewhere safe. Android only accepts updates signed with the same key.

Loom's release key has the certificate SHA-256 `5A:CB:BD:65:B5:6A:3D:A0:13:47:43:44:A7:28:F1:A6:CD:CF:EE:FC:E2:2F:45:CA:91:6F:5F:81:41:12:40:18`. Each build logs the certificate it was signed with (step **Show signing certificate**).

## Building

CI (`.github/workflows/build.yml`) runs on a standard GitHub runner in about 5 minutes. It does the following:
- Installs JDK 21 and the Android 17 SDK (platform `android-37.2`).
- Replaces the SDK's `android.jar` with one that also contains Android 17's hidden and system APIs. Some vendored libraries use those, as they do in GrapheneOS's own build. The jar is only used for compiling; nothing from it goes into the APK.
- Runs `gradle :app:assembleRelease` with the versions pinned in `gradle.properties` and the `gradle.lockfile`s.

To build locally (Linux or macOS, JDK 21, Gradle 9.8+):
1. Do the same `android.jar` replacement in your SDK.
2. Run `gradle :app:assembleRelease`.

The APK is written to `gradle/modules/app/build/outputs/apk/release/`.

The CI also pushes its logs to the `ci-logs` branch, which is handy when GitHub's own log viewer isn't available. That branch also has `hidden-api.txt`, which lists any calls to Android APIs that are private to the OS. Loom is a regular app, so Android blocks those calls, and each entry is a likely crash.

The **Device test** workflow (run it by hand from Actions) installs the latest build of the branch it's run from (normally `main`) on an emulator, makes it the home app, and either adds widgets through the picker goes through the feed panel against a small local test site (`build-support/devtest-feed`), checks the home screen lock and the grid change, (**feedtop**) selects article text and checks the Coming up card and the feed's widget, (**layout**) changes the grid to its smallest and largest sizes and back and compares the layout database before and after each change, (**icons**) installs GrapheneOS's apps and Brave from their official releases and checks their colored icons, or (**apps**) checks drawer tabs across an app update that renames its launch screen, renaming, hiding and the locked home screen's menus. The **release** box runs a test against a published release instead of the latest build. Screenshots and logs go to the `ci-devtest` branch. Google's Android 17 emulator image is currently unstable on CI's software graphics, so the **api** box can choose `36` to test on Android 16. Each build also lists any framework resources newer than Android 16 (`sdk-compat.txt` on `ci-logs`), which would crash there.

### Updating tools and libraries
Set `folio.useLatestTools=true` in `gradle.properties`, or run the workflow by hand with **latest** ticked. CI then builds with the newest Gradle plugin, Kotlin and libraries, and puts fresh `gradle.lockfile`s on the `ci-logs` branch. Copy those into `gradle/modules/*/`, update the versions in `gradle.properties`, and set the flag back to `false`.

## Layout

| Path | What |
|---|---|
| `launcher3/` | GrapheneOS Launcher3 with Loom's changes (Loom code is in `src/com/android/launcher3/folio/`) |
| `systemui/`, `frameworks/` | The GrapheneOS libraries Launcher3 links against |
| `flags/` | Feature-flag classes generated from GrapheneOS's release configuration |
| `gradle/modules/` | One Gradle module per library; sources stay in the directories above |
| `build-support/` | Flag generator, flag values, and the version helper |

`VENDORED.md` lists the upstream commits and the changes made for the Gradle build.

## Differences from GrapheneOS's launcher

- **Normal app:** Loom is installed like any other app, not as part of the OS. Recents and the gesture-navigation animations stay with the GrapheneOS launcher, because Android only lets the system launcher provide those.
- **Feature flags:** they are fixed to GrapheneOS's release values at build time.
- **Storage Scopes and Contact Scopes:** these shortcuts use GrapheneOS system APIs. Loom offers them only if the OS lets a regular app reach those APIs, and otherwise hides them.
- **App Functions:** Launcher3's App Functions service, which exposes the home screen to AI agents, is left out.

## Status

The APK builds, but it hasn't been tested on a device yet. Please report anything that crashes or looks wrong.

## Zapstore

Loom is set up for [Zapstore](https://zapstore.dev), the Nostr app store. `zapstore.yaml` is
the listing: where releases come from (each GitHub release's signed `Loom-X.Y.Z.apk` and its notes)
and the text the store shows.

Releases reach Zapstore through **Actions › Zapstore publish**, run from a phone after each
release. It needs a signer app that holds your Nostr key, such as Amber or nsec.app:

1. In the signer, make a bunker connection and copy its `bunker://` link.
2. Here, under **Settings › Secrets and variables › Actions**, add it as a secret named
   `SIGN_WITH`. The same link works for every app and every run.
3. Open **Actions › Zapstore publish › Run workflow**, give your `npub` and run it. Keep the
   signer open: it asks you to approve the connection, within three minutes, then each
   signature.

The first run also claims the app for your key, signing Zapstore's claim with the release key
from this repository's secrets; the key never leaves the run. A claim lasts about two years.
The run builds Zapstore's own publishing tool, zsp, with one added file
(`.github/zapstore/ci_proof_signer.go`) that does that signing. A small patch beside it
(`zsp-signer.patch`) keeps a relay that is down from blocking the request to your signer. The listing shows on zapstore.dev a few minutes
after a run. **Dry run** checks everything (listing, APK, claim) without a signer and sends
nothing.

**Zapstore claim** does the claim alone, for the **Claim this app** button on zapstore.dev:
paste the message it asks you to sign into **Actions › Zapstore claim › Run workflow**, then
copy the `signature:` and `cert:` lines from the run's summary back into the claim dialog.

## License

Apache License 2.0, like the AOSP and GrapheneOS code it's built from.

The app carries these texts too, in `gradle/modules/app/src/main/assets/licenses/`. When `LICENSE` or `NOTICE`
changes, copy it there as `LICENSE.txt` or `NOTICE.txt`.
