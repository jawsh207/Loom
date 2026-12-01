#!/usr/bin/env python3
# Copyright (C) 2026 The Folio Authors
# SPDX-License-Identifier: Apache-2.0
"""Emulator probe of long-pressing app icons for their shortcut menu.

1. Long-presses the same home screen icon, then a drawer icon, many times over.
2. Then, in rounds, does common things first (drawer, Home settings, Recents, the feed, another
   app, screen off, a long press on an empty spot) and long-presses a home icon after each one.
3. Switches dark mode on and off, which re-creates the launcher, and long-presses again.
Records whether the menu opened each time. The launcher logs (tag Launcher, "LongPressDiag")
show why a long press did nothing when it didn't open.

usage: devtest_shortcuts.py OUT_DIR LOOM_APK"""

import time

from devtest import PKG, find, log, save_logs, screen_size, setup_home, sh, snap
from devtest_grid import center, close_popup, go_home, long_press, open_drawer

TRIES = 15


def menu_open(name):
    """An app's shortcut menu offers its App info."""
    return bool(find(snap(name), r"^app info$"))


def first_home_icon(nodes):
    _, h = screen_size()
    for n in nodes:
        if n["text"] and n["click"] == "true" and n["bounds"][1] > h // 6:
            return n
    return None


def first_drawer_icon(nodes):
    _, h = screen_size()
    for n in nodes:
        if n["desc"] and n["click"] == "true" and n["bounds"][1] > h // 3:
            return n
    return None


def probe(label, pick, tries=TRIES):
    results = []
    for i in range(tries):
        node = pick(snap(f"{label}-pick{i}"))
        if node is None:
            log(f"  !! no {label} icon found")
            return
        long_press(*center(node))
        opened = menu_open(f"{label}-menu{i}")
        results.append(opened)
        close_popup()
        time.sleep(1)
    log(f"  {label}: menu opened {sum(results)} of {tries} long presses")
    log(f"  {label} results: {results}")


def do_drawer():
    open_drawer("before-drawer")
    close_popup()


def do_home_settings():
    sh(f"am start -a android.intent.action.APPLICATION_PREFERENCES -p {PKG}")
    time.sleep(4)
    close_popup()


def do_recents():
    sh("input keyevent KEYCODE_APP_SWITCH")
    time.sleep(2)
    sh("input keyevent KEYCODE_HOME")
    time.sleep(2)


def do_feed():
    w, h = screen_size()
    sh(f"input swipe 20 {h // 2} {w * 3 // 4} {h // 2} 300")
    time.sleep(2)
    close_popup()


def do_other_app():
    sh("am start -a android.settings.SETTINGS")
    time.sleep(3)
    close_popup()


def do_screen_off():
    sh("input keyevent KEYCODE_POWER")
    time.sleep(2)
    sh("input keyevent KEYCODE_WAKEUP")
    time.sleep(2)


def do_empty_spot_menu():
    w, h = screen_size()
    long_press(w // 2, h * 4 // 5)
    close_popup()


ACTIONS = [
    ("drawer", do_drawer),
    ("home-settings", do_home_settings),
    ("recents", do_recents),
    ("feed", do_feed),
    ("other-app", do_other_app),
    ("screen-off", do_screen_off),
    ("empty-spot-menu", do_empty_spot_menu),
]


def main():
    setup_home()
    go_home()
    probe("home-icon", first_home_icon)
    go_home()
    open_drawer("shortcuts-drawer")
    probe("drawer-icon", first_drawer_icon)
    go_home()
    for rnd in range(3):
        for name, action in ACTIONS:
            action()
            go_home()
            node = first_home_icon(snap(f"round{rnd}-{name}-pick"))
            if node is None:
                log(f"  !! no home icon after {name}")
                continue
            long_press(*center(node))
            opened = menu_open(f"round{rnd}-{name}-menu")
            close_popup()
            log(f"  round {rnd} after {name}: menu {'opened' if opened else 'DID NOT OPEN'}")
            go_home()
    # Dark mode re-creates the launcher (Loom doesn't handle that configuration change), as a
    # wallpaper colour change does. Long-press icons again after each switch.
    for mode in ("yes", "no"):
        sh(f"cmd uimode night {mode}")
        time.sleep(5)
        go_home()
        probe(f"night-{mode}-icon", first_home_icon, tries=3)
        go_home()
    save_logs()


if __name__ == "__main__":
    main()
