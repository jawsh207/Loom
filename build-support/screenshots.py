#!/usr/bin/env python3
# Copyright (C) 2026 The Folio Authors
# SPDX-License-Identifier: Apache-2.0
"""Takes Loom's store screenshots on an emulator. Used by .github/workflows/screenshots.yml.

The emulator runs an AOSP system image, so the home screen and drawer show Android's own apps
and nothing from Google. Loom becomes the home app; then the script makes two drawer tabs,
opens an app's long-press menu, Home settings and the grid screen, turns the feed panel on
with a made-up local feed (build-support/screenshots-feed, served by the workflow at
10.0.2.2:8000), opens the panel and an article, and finishes with the home screen in the dark
theme. The pictures go to OUT_DIR/shots; the step screenshots and UI dumps the device-test
helpers write stay in OUT_DIR for checking a run.

usage: screenshots.py OUT_DIR LOOM_APK"""

import re
import time

from devtest import OUT, adb, find, log, open_home_settings, save_logs, screen_size, setup_home, sh, snap, tap
from devtest_feed import add_feed, scroll_to
from devtest_grid import center, go_home, long_press, open_drawer

SHOTS = OUT / "shots"
SHOTS.mkdir(parents=True, exist_ok=True)
FEED = "http://10.0.2.2:8000/rss.xml"
shot_no = 0


def demo_mode():
    """A tidy status bar for store pictures: full battery and signal, no notification icons."""
    sh("settings put global sysui_demo_allowed 1")
    for extra in ("-e command enter",
                  "-e command battery -e level 100 -e plugged false",
                  "-e command network -e wifi show -e level 4",
                  "-e command network -e mobile show -e datatype none -e level 4",
                  "-e command notifications -e visible false"):
        sh(f"am broadcast -a com.android.systemui.demo {extra} > /dev/null")


def shot(name):
    """Saves the screen as the next numbered picture. Taken from the emulator's side, as the
    device tests do: screencap inside the guest can crash SurfaceFlinger on the software GPU."""
    global shot_no
    demo_mode()
    time.sleep(1)
    shot_no += 1
    path = (SHOTS / f"{shot_no:02d}-{name}.png").resolve()
    adb("emu", "screenrecord", "screenshot", str(path))
    log(f"shot {path.name}")


def tap_match(pattern, name, wait=2.0):
    """Taps the first element whose text or description matches [pattern]; True if found."""
    n = find(snap(name), pattern)
    if not n:
        log(f"  !! nothing matching /{pattern}/")
        return False
    tap(n)
    time.sleep(wait)
    return True


def type_text(text):
    sh("input text '" + text.replace(" ", "%s") + "'")
    time.sleep(1)


def app_in_drawer(nodes, names):
    """The first of [names] that the drawer shows as an icon."""
    for name in names:
        if any(re.fullmatch(name, n["desc"], re.I) for n in nodes):
            return name
    return None


def put_in_new_tab(app, tab, nodes, picture=None):
    """Long-presses [app] in the drawer and adds it to a new tab called [tab]."""
    icon = find(nodes, "^" + app + "$")
    if not icon:
        log(f"  !! no {app} in the drawer")
        return
    long_press(*center(icon))
    if picture:
        shot(picture)
    if not tap_match(r"^add to tab$", f"{app}-menu"):
        return
    tap_match(r"^new tab$", f"{app}-new-tab")  # offered once a tab already exists
    type_text(tab)
    tap_match(r"^ok$", f"{app}-tab-ok")


def main():
    setup_home()
    # Gesture navigation, as on a phone set up today.
    sh("cmd overlay enable-exclusive --category com.android.internal.systemui.navbar.gestural")
    time.sleep(4)
    go_home()
    time.sleep(3)
    shot("home")

    # The drawer, with two tabs of Android's own apps.
    nodes = open_drawer("drawer", r"^settings$")
    if nodes:
        first = app_in_drawer(nodes, ["Calculator", "Clock", "Files", "Calendar"])
        if first:
            put_in_new_tab(first, "Tools", nodes, picture="app-menu")
        time.sleep(2)
        nodes = snap("drawer-tab1")
        second = app_in_drawer(nodes, ["Camera", "Gallery", "Music", "Photos"])
        if second:
            put_in_new_tab(second, "Media", nodes)
        time.sleep(2)
        sh("input keyevent KEYCODE_BACK")
        time.sleep(2)
        nodes = open_drawer("drawer-again", r"^settings$")
        shot("drawer")
        if tap_match(r"^tools$", "tab-tools"):
            shot("drawer-tab")
    go_home()

    # Home settings and the grid.
    open_home_settings()
    shot("settings")
    n = scroll_to(r"^grid$", "settings-grid")
    if n:
        tap(n)
        time.sleep(3)
        shot("grid")
        sh("input keyevent KEYCODE_BACK")
        time.sleep(2)

    # The feed panel, with the made-up feed.
    open_home_settings()
    n = scroll_to(r"^feeds$", "settings-feeds")
    if n:
        tap(n)
        time.sleep(4)
        if tap_match(r"^feed panel$", "feeds-enable"):
            add_feed(FEED, "fieldnotes")
            time.sleep(15)
            sh("input keyevent KEYCODE_HOME")
            time.sleep(3)
            sh("input keyevent KEYCODE_HOME")  # the first page
            time.sleep(2)
            w, h = screen_size()
            sh(f"input swipe {w // 8} {h // 2} {w * 7 // 8} {h // 2} 400")
            time.sleep(6)
            shot("feed")
            if tap_match(r"tide pools", "feed-article", wait=8):
                shot("article")
                sh("input keyevent KEYCODE_BACK")
                time.sleep(2)
            sh("input keyevent KEYCODE_BACK")
            time.sleep(2)

    # The home screen in the dark theme.
    sh("cmd uimode night yes")
    time.sleep(4)
    go_home()
    sh("input keyevent KEYCODE_HOME")
    time.sleep(4)
    shot("home-dark")
    sh("cmd uimode night no")
    save_logs()


if __name__ == "__main__":
    main()
