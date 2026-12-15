#!/usr/bin/env python3
# Copyright (C) 2026 The Folio Authors
# SPDX-License-Identifier: Apache-2.0
"""Takes Loom's store screenshots on an emulator. Used by .github/workflows/screenshots.yml.

The emulator runs an AOSP system image, so the home screen and drawer show Android's own apps
and nothing from Google. Loom becomes the home app; the script puts a widget, a few apps and a
folder on the home screen and hides the emulator's carrier app, then makes two drawer tabs,
opens an app's long-press menu, Home settings and the grid screen, turns the feed panel on
with a made-up local feed (build-support/screenshots-feed, served by the workflow at
10.0.2.2:8000), opens the panel and an article, and finishes with the home screen in the dark
theme. The pictures go to OUT_DIR/shots; the step screenshots and UI dumps the device-test
helpers write stay in OUT_DIR for checking a run.

usage: screenshots.py OUT_DIR LOOM_APK"""

import re
import time

from devtest import (OUT, adb, add_widget_attempt, find, find_id, log, open_home_settings, save_logs, screen_size,
                     setup_home, sh, snap, tap)
from devtest_feed import add_feed, scroll_to
from devtest_grid import center, go_home, long_press

SHOTS = OUT / "shots"
SHOTS.mkdir(parents=True, exist_ok=True)
FEED = "http://10.0.2.2:8000/rss.xml"
shot_no = 0


def open_drawer(name, _marker=None, tries=3):
    """Swipes up to the app drawer; returns its nodes once its search box shows (by view id: the
    box shows no text, and app names alone can't tell the drawer from the home screen)."""
    w, h = screen_size()
    for attempt in range(tries):
        sh(f"input swipe {w // 2} {h * 4 // 5} {w // 2} {h // 5} 300")
        time.sleep(3)
        nodes = snap(f"{name}-{attempt}")
        if find_id(nodes, "search_container_all_apps"):
            return nodes
        go_home()
        time.sleep(2)
    return None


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


def drag_to_home(app, x, y, hover=False):
    """Drags [app] from the drawer onto the home screen at x, y: a long press, a slow move and,
    with [hover], a pause over the spot, which is what makes a folder when another app is there."""
    icon = None
    for attempt in range(3):  # the drawer sometimes doesn't open on the first swipe
        nodes = open_drawer(f"drag-{app}-{attempt}", r"^search apps$")
        icon = find(nodes or [], "^" + app + "$")
        if icon:
            break
        go_home()
        time.sleep(3)
    if not icon:
        log(f"  !! no {app} to drag")
        return
    ix, iy = center(icon)
    sh(f"input motionevent DOWN {ix} {iy}")
    time.sleep(1.2)
    for i in range(1, 11):
        sh(f"input motionevent MOVE {ix + (x - ix) * i // 10} {iy + (y - iy) * i // 10}")
        time.sleep(0.1)
    for _ in range(12 if hover else 2):
        sh(f"input motionevent MOVE {x} {y}")
        time.sleep(0.15)
    sh(f"input motionevent UP {x} {y}")
    time.sleep(3)


def hide_app(app):
    """Hides [app] from the drawer with Loom's own Hide (long-press menu)."""
    nodes = open_drawer(f"hide-{app}", r"^search apps$")
    icon = find(nodes or [], "^" + app + "$")
    if not icon:
        go_home()
        return
    long_press(*center(icon))
    if tap_match(r"^hide$", f"hide-{app}-menu"):
        n = find(snap(f"hide-{app}-confirm"), r"^hide$")
        if n:
            tap(n)
            time.sleep(2)
    go_home()


def put_in_new_tab(app, tab, nodes, picture=None):
    """Long-presses [app] in the drawer and adds it to a new tab called [tab]. The first long
    press is pictured, as the menu shows Rename, Add to tab and Hide."""
    icon = find(nodes, "^" + app + "$")
    if not icon:
        log(f"  !! no {app} in the drawer")
        return
    long_press(*center(icon))
    if picture and not any(SHOTS.glob(f"*-{picture}.png")):
        shot(picture)
    if not tap_match(r"^add to tab$", f"{app}-menu"):
        return
    tap_match(r"^new tab$", f"{app}-new-tab")  # offered once a tab already exists
    tap_match(r"^tab name$", f"{app}-tab-field", wait=1)  # the text box, so typing lands in it
    type_text(tab)
    tap_match(r"^ok$", f"{app}-tab-ok")


def main():
    setup_home()
    # Gesture navigation, as on a phone set up today.
    sh("cmd overlay enable-exclusive --category com.android.internal.systemui.navbar.gestural")
    time.sleep(4)
    go_home()
    time.sleep(3)

    # A widget and a few apps on the home screen, two of them in a folder.
    add_widget_attempt("widget")
    w, h = screen_size()
    row = int(h * 0.64)
    cols = [w // 8, w * 3 // 8, w * 5 // 8, w * 7 // 8]
    hide_app("TMoble")  # the emulator's carrier app
    drag_to_home("Calendar", cols[0], row)
    go_home()
    cal = next((n for n in snap("home-calendar") if re.fullmatch("calendar", n["desc"], re.I)
                and n["bounds"][1] > h // 3), None)  # the icon, not the widget
    if cal:
        drag_to_home("Clock", *center(cal), hover=True)  # held over Calendar: a folder
    drag_to_home("Contacts", cols[1], row)
    drag_to_home("Files", cols[2], row)
    drag_to_home("Settings", cols[3], row)
    go_home()
    time.sleep(3)
    shot("home")

    # The drawer, with two tabs of Android's own apps.
    nodes = open_drawer("drawer", r"^search apps$")
    if nodes:
        # Retried: the name doesn't always land in the dialog on the first go.
        for _ in range(2):
            first = app_in_drawer(nodes, ["Calculator", "Clock", "Files", "Calendar"])
            if first:
                put_in_new_tab(first, "Tools", nodes, picture="app-menu")
            time.sleep(2)
            nodes = snap("drawer-tab1")
            if find(nodes, r"^tools$"):
                break
            sh("input keyevent KEYCODE_BACK")
            time.sleep(1)
            nodes = open_drawer("drawer-retry", r"^search apps$") or []
        for _ in range(2):
            second = app_in_drawer(nodes, ["Camera", "Gallery", "Music", "Photos"])
            if second:
                put_in_new_tab(second, "Media", nodes)
            time.sleep(2)
            nodes = snap("drawer-tab2")
            if find(nodes, r"^media$"):
                break
            sh("input keyevent KEYCODE_BACK")
            time.sleep(1)
            nodes = open_drawer("drawer-retry2", r"^search apps$") or []
        time.sleep(2)
        sh("input keyevent KEYCODE_BACK")
        time.sleep(2)
        nodes = open_drawer("drawer-again", r"^search apps$")
        log("  drawer shows: " + ", ".join(n["desc"] for n in (nodes or []) if n["desc"]))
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

    # The feed panel: turned on in Home settings, then the made-up feed added from the panel.
    open_home_settings()
    n = scroll_to(r"^feeds$", "settings-feeds")
    if n:
        tap(n)
        time.sleep(4)
        if tap_match(r"^feed panel$", "feeds-enable"):
            sh("input keyevent KEYCODE_HOME")
            time.sleep(3)
            sh("input keyevent KEYCODE_HOME")  # the first page
            time.sleep(2)
            w, h = screen_size()
            sh(f"input swipe {w // 8} {h // 2} {w * 7 // 8} {h // 2} 400")
            time.sleep(4)
            add_feed(FEED, "fieldnotes")
            time.sleep(15)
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
