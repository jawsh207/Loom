/*
 * Copyright (C) 2026 The Folio Authors
 * SPDX-License-Identifier: Apache-2.0
 */
package com.android.launcher3.folio

import android.os.Build
import android.util.Log
import java.text.SimpleDateFormat
import java.util.ArrayDeque
import java.util.Date
import java.util.Locale

/**
 * Temporary: a short history of long presses on icons and why a menu didn't open. It's shown on
 * the Long-press log screen (Home settings) so it can be copied after a failure. Kept in memory
 * only, the last [MAX] lines, lost when Loom is closed. Remove it with the other diagnostics once
 * the cause is found.
 */
object LongPressLog {
    private const val MAX = 300
    private val lines = ArrayDeque<String>()
    private val time = SimpleDateFormat("HH:mm:ss.SSS", Locale.US)

    @JvmStatic
    @Synchronized
    fun log(message: String) {
        Log.d("Launcher", "LongPressDiag: $message")
        lines.addLast(time.format(Date()) + "  " + message)
        while (lines.size > MAX) lines.removeFirst()
    }

    /** The lines for copying, with the device they came from. */
    @JvmStatic
    @Synchronized
    fun dump(): String {
        if (lines.isEmpty()) return ""
        return "Loom long-press log, ${Build.MODEL}, Android ${Build.VERSION.RELEASE}\n" +
            lines.joinToString("\n")
    }

    @Synchronized
    fun clear() = lines.clear()

    /** The Loom methods that led here, innermost first, for finding the path of a popup. */
    @JvmStatic
    fun callers(): String = Throwable().stackTrace
        .filter { it.className.startsWith("com.android.launcher3") }
        .take(10)
        .joinToString(" < ") { "${it.className.substringAfterLast('.')}.${it.methodName}:${it.lineNumber}" }
}
