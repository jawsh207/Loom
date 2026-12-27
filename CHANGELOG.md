# Changes

What's new in each Loom release (called Folio before 0.3). The **Unreleased** section collects changes as they land;
**Build release** publishes it as the release notes and files it under the new version.

## Unreleased

- The app file now carries the license texts of the open-source parts Loom is built from.

## 0.6.9 (2026-12-22)

- Loom now needs Android 16 or later. On older versions, the Loom you have keeps working but gets no more updates.

## 0.6.8 (2026-12-15)

- Fixed: widgets could shrink, with extra empty space around them, until Loom was restarted. It could happen when the phone rotated or switched to dark mode while a full-screen app was open.

## 0.6.7 (2026-12-09)

- Updated to GrapheneOS's latest launcher: work profile apps no longer turn up in app search while the work profile is paused or locked.
- New in Home settings: **Show long app names** shows long names on two lines in the app drawer and search (shown only when the phone's language is English, the only case where it works), and **Landscape mode** keeps the home screen sideways (phones only).

## 0.6.6 (2026-12-01)

- Fixed: locking with the double-tap gesture could open the hold-to-unlock popup when the screen came back on. Power button and screen timeout locks weren't affected.

## 0.6.5 (2026-12-01)

- Fixed: icon long presses could stop working after the wallpaper changed, until Loom was restarted.

## 0.6.4 (2026-11-30)

- Changed: unlocking the home screen (Lock home screen) no longer ends after 45 seconds. It stays unlocked until you choose **Lock desktop** from an empty spot's menu, leave Loom for another app, or turn the screen off. Rotating the phone keeps it unlocked.

## 0.6.3 (2026-11-26)

- Coming up (Manage feeds › At the top) now only shows calendar events in the next 7 days, instead of the next events however far ahead.

## 0.6.2 (2026-11-23)

- **Widget first** (Manage feeds › At the top): puts the widget above the Coming up card instead of below it. It shows once both are turned on.
- Coming up now updates as soon as you add, change or remove a calendar event or alarm, instead of waiting or needing to be turned off and on.

## 0.6.1 (2026-11-23)

- The widget at the top of the feed now starts at the height it would have on the home screen, and the handle under it drags it taller or shorter (double-tap the handle to fit the widget again).
- Coming up: events that sync apps saved without an attendee status no longer go missing, and when there are no events the card now says why (no upcoming events, or no calendars shared by your calendar app).

## 0.6.0 (2026-11-23)

- **At the top** (Home settings › Feeds › Manage feeds): two things that can sit above your stories. **Coming up** shows today's date, your next alarm and your next 4 calendar events, however far ahead (it asks for calendar access when you turn it on). **Widget** puts one widget of your choice at the top of the feed.
- Article text in the feed panel can now be selected and copied: long-press a word, then drag the handles.
- Fixed: the **App names** switch in Wallpaper & style didn't work; turning it on or off now shows or hides the names under home screen icons.

## 0.5.0 (2026-11-16)

- Changing the grid size (Home settings › Grid) no longer resets your home screen. Everything is kept: items stay put where they fit, anything that doesn't moves to the nearest free spot or a new page, dock icons that don't fit the dock move to the home screen, and widgets bigger than the grid shrink to fit.
- TalkBack: the Grid screen's − and + buttons now say what they change ("More dock icons", "Fewer app drawer columns"), and can be translated.
- Fixed: on Android 16 and older, having a widget on the home screen made Loom crash.
- Fixed: Private Space didn't show in the app drawer. It now appears at the bottom, where it can be unlocked and locked. It shows there even while locked, because Android only lets apps that are part of the system read the "hide when locked" setting.

## 0.4.7 (2026-11-15)

- **Allow home screen rotation** now covers Loom's settings screens too: with it off they stay upright like the home screen.
- Fixed: in the light theme, the selected tab in the app drawer had pale text that was hard to read. It's white now.
- Backup & restore: after restoring, Home settings now reopens on its main page instead of the Backup & restore screen.

## 0.4.6 (2026-11-14)

- **Backup & restore** (Home settings): save your home screen and dock (pages, folders, widgets, shortcuts), Loom's settings, drawer tabs, renamed and hidden apps, and feeds to a file, and bring them back later or on another phone. Restoring replaces your current setup and restarts Loom; widgets on a new phone need a tap to set up again.
- **Allow home screen rotation** (Home settings): lets the home screen turn with the phone when auto-rotate is on. Off by default, which keeps it upright as before.
- Fixed: the icon shape picked in Wallpaper & style changed the home screen's icons but not the app drawer's. The drawer and search now follow it too.

## 0.4.5 (2026-11-14)

- New app icon: a loom whose threads weave a house, in Loom's colors on deep navy. It's an adaptive icon, so it fits whatever icon shape the phone uses, and it has a one-color version for themed icons.

## 0.4.4 (2026-11-13)

- Fixed: a cover folder's notification dot was sometimes drawn in the middle of the icon instead of at its corner (after the launcher restarted, until the folder had been opened).

## 0.4.3 (2026-11-12)

- Colorful GrapheneOS icons are always on, and **Home settings › Icons** is gone.
- Icon pack support is removed, along with **Edit icon** in app menus, which picked icons from packs. Icons are the apps' own, with GrapheneOS's apps and Brave in color.

## 0.4.2 (2026-10-27)

- Smaller and faster: release builds are now shrunk and optimized (R8), as GrapheneOS builds its launcher. The APK drops from about 69 MB to under 9 MB, and the Compose screens (feed panel, Manage feeds, Grid) run smoother.

## 0.4.1 (2026-10-27)

- Fixed: home screen accessibility actions (Widgets, Home settings and the others TalkBack offers on the home screen) did nothing when chosen. Fix from GrapheneOS's launcher.

## 0.4.0 (2026-10-24)

- Feed reader: **Listen** reads the article out loud with your phone's default text-to-speech engine. Tap it again to pause and once more to carry on from the same paragraph; the article scrolls along as it's read, and reading stops when you leave the article.
- Feed reader: the **Open in browser** button is gone from articles (and from the long-press menu on stories). **Share** now sends just the article's web address, so you can pick a browser from the share sheet to open it there, or send the link to someone.
- Feed reader: **Text size** moved from the article's toolbar to **Manage feeds › Style**, under the story style.

## 0.3.8 (2026-10-22)

- Neutral backgrounds like Settings and Contacts: the app drawer, folders, long-press menus and the feed panel take their page and card colors straight from the system, as Settings does: neutral greys with **Other colors** in Wallpaper & style, tinted by the wallpaper with **Wallpaper colors**; the accent color is kept for highlights. Manage feeds, Style and Grid now group their rows into rounded cards, like Settings.
- Home settings (and its Icons and Gestures pages) now looks like Settings too: a neutral page with its rows grouped into rounded cards.

## 0.3.7 (2026-10-22)

- Colorful GrapheneOS icons: Camera is now light blue (the blue of Open Camera's icon) instead of red.
- Fixed: in dark mode, article text and the feed panel's icons (refresh, ⋮) were black. They're light again.
- Loom's own screens (feed panel, Manage feeds, Style, Grid, the lock popup) use Material 3 Expressive with the system's color roles, so they match Settings and the other system apps. The home screen, app drawer, folders and menus already used the system's colors.

## 0.3.6 (2026-10-21)

- Feed panel: **Large images** card style, with the article's picture across the top and the title, source and time underneath. Choose it in **Manage feeds › Style** (below the Feed panel switch).
- Feed panel: **Unread** and **Starred** moved from the top of the list into the ⋮ menu.
- The feed panel now looks like the app drawer: the home screen fades out behind it as it slides in, its edge has the drawer's rounded corners, and it uses the drawer's colors (following light and dark mode).

## 0.3.5 (2026-10-21)

### Icons
- **Colorful GrapheneOS icons**: GrapheneOS's own apps (Camera, Apps, PDF Viewer, Auditor, Info, Vanadium, and Phone, Messaging, Contacts and the other built-in apps with GrapheneOS's black-on-white icons) now show their symbol in white on a color of their own, and Brave shows its lion in white on orange. Only icons that really are a symbol on a light background change. An icon pack's own icon or one picked with **Edit icon** still comes first, and the switch is in **Home settings › Icons**.

## 0.3.4 (2026-10-19)

### Fixed
- Apps no longer drop out of their drawer tab after an update. Some apps (banking apps especially) rename their launch screen in updates, and tabs used to track apps by that name; they now track the app itself. Apps that already fell out of a tab this way go back into it. A custom icon picked with **Edit icon** survives such updates too.

### New
- **Rename** apps from their long-press menu, in the app drawer or on the home screen. The new name shows everywhere, including search; **Original name** puts it back.
- **Hide** apps from the app drawer from their long-press menu. Type **hidden** in the drawer's search bar to list them; long-press one and pick **Unhide** to bring it back.

### Changed
- On a locked home screen, long-pressing an app shows its usual menu again (shortcuts, App info, Rename...); moving and removing stay blocked. Touch and hold an empty spot to unlock.

## 0.3.3 (2026-10-17)

- Feed panel: going back from an article returns you to the same place in the feed list instead of the top.

## 0.3.2 (2026-10-16)

- Feed panel: a **Back to top** button appears when you start scrolling back up through the feed list or an article; tap it to jump to the top.

## 0.3.1 (2026-10-12)

- The home screen lock popup now always opens in the middle of the screen.
- The app drawer's tabs are centred when they fit; when there are more than fit, they scroll as before.
- The back gesture now works in the feed panel: it closes the article you're reading, and from the list it closes the panel.

## 0.3.0 (2026-10-09)

- **Folio is now Loom.** A loom weaves separate threads into a single fabric, much as Loom weaves folder covers, drawer tabs, icon packs, a feed reader and more into one home screen. New woven icon to match.
- It installs over Folio as an update: your home screen, settings and feeds carry over.

## 0.2.5 (2026-10-09)

- New **Gestures** screen in settings with **Swipe down for notifications** and **Double-tap to lock**.
- **Apps list** is gone from the home screen's long-press menu (swipe up to open the app drawer).
- **Add to home screen** is gone from the app drawer's long-press menu (drag an app to the home screen instead).

## 0.2.4 (2026-10-09)

### Home screen lock
- Long-pressing anything on a locked home screen (an icon, folder, widget or an empty spot) now shows a popup. Touch and hold its **Hold to unlock** button to unlock the home screen for 45 seconds; it then locks again by itself (after any drag in progress ends).
- While locked, long-pressing an app icon shows this popup instead of the app's menu; the menu is back once unlocked.

### Grid
- Changing the home screen or dock size now resets the home screen and dock to the standard layout for the new size (dock apps, plus Email and Gallery on the first page), instead of leaving them empty. The warning now reads **Reset your home screen?**

### Settings
- New **Icons** screen with **Icon pack** and **Style other icons**; its entry shows the current icon pack.
- The **Feed panel** switch now lives only in **Feeds** (no duplicate on the main screen), and Feeds can be opened while the panel is off.
- **Lock home screen** moved to the bottom of the settings screen.

## 0.2.3

- Changing the home screen grid asks first, then clears the home screen and dock for a fresh start; apps stay in the drawer. Changing only the drawer columns keeps everything.
- New **Lock home screen** setting: shortcuts, folders and widgets on the home screen and dock can't be moved, removed, resized or added.

## 0.2.2

- Choose the home screen's columns and rows, the dock size and the app drawer's columns in **Home settings › Grid**, with a live preview.

## 0.2.1

- New feed panel left of the home screen: RSS, Atom and JSON feeds, OPML import and export, and articles shown as clean text and images instead of the whole web page. Off by default; turn it on in Home settings.
- Adding widgets to the home screen works again.
