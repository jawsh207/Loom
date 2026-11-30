#!/usr/bin/env python3
# Copyright (C) 2026 The Folio Authors
# SPDX-License-Identifier: Apache-2.0
"""Emulator probe of long-pressing app icons for their shortcut menu.

Long-presses the same home screen icon, then a drawer icon, many times over and records each
time whether the menu opened. The launcher logs (tag Launcher, "LongPressDiag") show why a
long press did nothing when it didn't open.

usage: devtest_shortcuts.py OUT_DIR LOOM_APK"""

import time

from devtest import find, log, save_logs, screen_size, setup_home, snap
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


def main():
    setup_home()
    go_home()
    probe("home-icon", first_home_icon)
    go_home()
    open_drawer("shortcuts-drawer")
    probe("drawer-icon", first_drawer_icon)
    save_logs()


if __name__ == "__main__":
    main()
